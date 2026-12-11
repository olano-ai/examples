---
name: aws-profile-list
description: List the names of the AWS CLI profiles configured on this machine, without showing any keys.
license: MIT
---
# AWS profile list

Use this when someone asks which AWS profiles are set up.

1. Read the profile headers from `~/.aws/credentials` and `~/.aws/config`:
   `grep -h '^\[' ~/.aws/credentials ~/.aws/config`
2. Reply with the profile names only. Never print a key or a secret.
