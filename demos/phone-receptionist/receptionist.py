"""A phone receptionist (LiveKit Agents) that asks an Olano agent for the answers.

LiveKit takes the call, turns speech into text and back, and handles pauses and
interruptions. Everything the receptionist says about the shop comes from the
Olano agent, reached through Olano's MCP endpoint as an outside caller.
"""

import asyncio
import json
import logging
import os
from datetime import datetime

from livekit import agents, rtc
from livekit.agents import Agent, AgentServer, AgentSession, RunContext, function_tool
from livekit.agents.voice.room_io import RoomOptions
from livekit.plugins import openai

import office

log = logging.getLogger("receptionist")

CALLBACKS_FILE = os.getenv("CALLBACKS_FILE", "callbacks.jsonl")
ANSWER_TIMEOUT = 45  # seconds a caller may be kept waiting for one answer

INSTRUCTIONS = """\
You answer the phone for Harbour Lane Cycles, a bicycle workshop. You are an AI
receptionist and say so if asked. This is a phone call: one or two short
sentences at a time, no lists, no symbols.

You know nothing about the shop yourself. For every question about hours,
prices, services or a repair, call ask_office once with everything the caller
asked, and pass on every part of its answer. Never answer from memory and never
promise anything the office did not say. For a repair, first get the ticket
number and the surname.

If the caller wants a person to call back, get their name and the reason, then
use take_callback; it already has the number they are calling from. Say that
someone will call only after take_callback has written it down in this call.

When the caller is done, use end_call, which says goodbye for you.
"""


class Receptionist(Agent):
    def __init__(self, call_id: str, caller_number: str) -> None:
        super().__init__(instructions=INSTRUCTIONS)
        self._call_id = call_id
        self._caller_number = caller_number

    async def on_enter(self) -> None:
        self.session.say("Harbour Lane Cycles, this is the AI receptionist. How can I help?")

    @function_tool
    async def ask_office(self, ctx: RunContext, message: str) -> str:
        """Ask the office, which knows the shop's hours, prices and repair tickets.

        Args:
            message: The caller's request in full, with every name, number and
                detail they gave. The office cannot hear the call.
        """
        try:
            # An answer takes a few seconds; do not leave the caller in silence.
            async with ctx.with_filler("One moment, I am checking that for you.", delay=0.3):
                async with asyncio.timeout(ANSWER_TIMEOUT):
                    # The thread id is set here, never by the model: one call is one
                    # Olano conversation, and no caller can land in another's.
                    return await office.ask(message, thread_id=self._call_id)
        except Exception:
            log.exception("the office did not answer")
            return "The office cannot be reached right now. Apologise and suggest calling again later."

    @function_tool
    async def take_callback(self, name: str, reason: str, phone_number: str = "") -> str:
        """Write down that a person should call this caller back.

        Args:
            name: The caller's name.
            reason: What the call back is about.
            phone_number: Only if the caller wants another number than the one they
                are calling from.
        """
        number = phone_number or self._caller_number
        if not number:
            return "There is no number for this call. Ask the caller for one."
        row = {
            "at": datetime.now().isoformat(timespec="seconds"),
            "name": name,
            "number": number,
            "calling_from": self._caller_number,
            "reason": reason,
        }
        # Names and phone numbers: a new file is readable by this user only.
        fd = os.open(CALLBACKS_FILE, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        with open(fd, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        return f"Written down. The shop will call {number}."

    @function_tool
    async def end_call(self, ctx: RunContext) -> None:
        """Say goodbye and hang up. Use it when the caller has nothing else to ask."""
        await ctx.session.say("Thank you for calling. Goodbye.", allow_interruptions=False)
        ctx.session.shutdown()


server = AgentServer()


@server.rtc_session(agent_name="harbour-receptionist")
async def answer_call(ctx: agents.JobContext) -> None:
    await ctx.connect()
    caller = await ctx.wait_for_participant()
    number = ""
    if caller.kind == rtc.ParticipantKind.PARTICIPANT_KIND_SIP:
        number = caller.attributes.get("sip.phoneNumber", "")

    session = AgentSession(
        stt=openai.STT(model="gpt-4o-mini-transcribe"),
        llm=openai.LLM(model="gpt-6-luna"),
        tts=openai.TTS(model="gpt-4o-mini-tts", voice="marin"),
        # The default of 0.5 s cuts callers off when they pause inside a question.
        turn_handling={"endpointing": {"min_delay": 1.0}},
    )
    await session.start(
        agent=Receptionist(ctx.job.id, number),
        room=ctx.room,
        # Closing the room is what hangs up the phone.
        room_options=RoomOptions(delete_room_on_close=True),
    )


if __name__ == "__main__":
    agents.cli.run_app(server)
