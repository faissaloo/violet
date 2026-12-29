# KDE theme work

Read [DESIGN.md](DESIGN.md) before changing icons, rendering, desktop styling or installation. Use the approved preview and lighting references linked there. See [the setup guide](docs/setup.md) for build and verification steps.

Build dedicated physical objects for each application. Exclude creatures and imported app-logo badges.

Keep machine-specific inventory and backups local. Preserve application launch commands, user layout and unrelated settings. Verify resolution through KDE after installing.

## Spoken progress summaries

When working in the terminal, post brief updates at meaningful milestones such as after investigation, before major changes, after tests or when blocked.

```sh
~/.local/bin/codex-progress post --topic "KDE theme" "The icon resolution checks passed."
```

Reuse a short topic throughout the thread. Keep the combined announcement under 15 seconds, the topic within 48 characters and the update within 160. Exclude secrets, sensitive data and long numbers. If posting fails, continue silently. Use `~/.local/bin/codex-progress history` for recent updates and `--thread ID` to filter. The mute and unmute commands control speech while desktop notifications and history continue.

## Git checkpoints

Commit each coherent, verified milestone in the repository that owns the files.
Review staged paths and the diff before committing. Keep concurrent edits separate.
For dock or widget changes, commit inside `plank-reloaded` first. Check that the
pinned revision is available on its public remote before publishing a parent
commit that updates it. Push only when the user has authorised publication.
