# Conversation Backup and GitHub Sync Policy

## Trigger and scope

Create a new archive only when Joker explicitly asks to back up a conversation. During that backup task, add the completed archive to this private repository, commit it, and push it to `origin/main` without asking for a second confirmation for this already-authorized sync.

This is an in-task workflow, not a background watcher. Do not capture every conversation, monitor chat history, or upload unrelated conversations unless Joker separately and explicitly changes this scope.

## Layout for future backups

Keep the original 2026-11-03 archive at the repository root. Put each later backup in its own non-overwriting folder using this pattern:

```text
archives/YYYY-MM-DD-short-topic/
  README.md
  conversation.md
  sources.md                 # when research sources were used
  assets/                     # requested transcripts or other deliverables
```

Preserve the substantive user questions, assistant answers, and deliverables that belong to the requested backup. Do not include repetitive progress notices or internal tool-call logs unless explicitly requested.

## Privacy and content handling

- Keep this repository private; do not change its visibility.
- Do not include credentials, access tokens, cookies, or unrelated personal data.
- Do not add raw video/audio, temporary files, or source media unless specifically requested and appropriate.
- Before committing, verify that only the intended backup files are staged.

## Commit and push

Use the GitHub identity “Joker” for the commit author, preserve the existing repository and global Git configuration, and push the completed commit to `main`. If authentication fails, the repository is no longer private, or unexpected files are staged, stop and report the issue rather than changing access or scope.
