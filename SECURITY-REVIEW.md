# Hypernous security review

This is a local preview. The current build is ad-hoc signed. It has not been independently audited, Developer ID signed or notarized. Do not market it as end-to-end encrypted. A cloud model must process the content it receives, even when HTTPS encrypts it in transit.

## What changes in this build

For fresh Mac preferences the command mode is Guide, the capture scope is one app, and no app is preselected. Confirmations start on, Drive requires consent, memory is off and the Mac task list is not saved by default. Scope, mode and memory choices persist. Existing preferences may differ. These Mac defaults do not change the separate CLI, MCP and other desktop clients' behavior.

The Mac interface no longer starts or offers the upstream updater. The shipped feed key list is empty. Configure a separate, verified release process before enabling updates. The app has its own identifier and support directory. The preview does not migrate old settings or credentials.

## Data flow and remaining release work

| Boundary | Risk | Required verification before offering a paid download |
| --- | --- | --- |
| Microphone, Accessibility and screen capture → app | Unintended disclosure of other windows, notifications or secrets | Test with synthetic sensitive data, overlapping windows, app switching, target termination, permission revocation and no target. Verify that no out-of-scope frame or text is sent. Check that sharing indicators match actual recipients. |
| App → Python service | Untrusted service or unintended network exposure | The Mac app only accepts plaintext WebSocket URLs for loopback hosts and rejects embedded user credentials. Remote URLs require wss. Before release, verify authenticated session setup and endpoint ownership across every client. Test disconnects and expired sessions. |
| Service → planning, speech, decision and Live providers | Screen text, voice, task content and notes may leave the computer | Inventory each recipient and its retention terms. Reconfirm after changes. Test each configuration with controlled network capture and dummy data. Do not advertise fully offline operation until every selected path is verified. |
| Untrusted content → model → action | A page or message may contain misleading instructions | Treat displayed content as untrusted. Test that the user can stop, reject and time out consequential actions. Require explicit user approval for sends, purchases, deletion and credential entry in the commercial build, even if a model suggests otherwise. Current users can change confirmation settings. |
| Local files and credentials | Tasks, logs and errors can expose private content | Inspect login Keychain handling, local configuration, crash output, memory, history and runs. Redact by default. Provide retention limits and deletion. Confirm permissions and backups. Never request customer API keys or full logs for support. |
| Installer and updates | Tampering or unexpected provenance | Use an owned bundle ID and signing team. Verify pinned dependencies, generate an inventory, review licenses, sign all components, notarize and staple. Test clean installation on a second Mac. Check update keys, rollback and revocation separately. |
| Website and checkout | Unnecessary tracking, compromised downloads or incorrect billing | Keep the demo synthetic. Host checkout with a vetted processor. Keep secrets server-side. Verify webhook signatures and idempotency before automated delivery. Publish privacy, refund, support and incident contact details. |

## Storage and deletion

The task-history toggle in Settings → Privacy only controls the Mac task history file. A session still needs working state. Turning history off does not erase previously saved files. History can include commands and typed content. Optional memory, app notes, diagnostic logs, CLI runs and provider retention are separate. A local planner can still be paired with cloud speech or decisions.

## Verification

Run the Mac tests and the app's isolated demo self-test with synthetic data. Use scripts/check-commercial-build.sh on an intended public app bundle. A passing preflight checks distribution prerequisites only. It cannot certify the data-handling or model behavior described above.

Use [private vulnerability reporting](https://github.com/MarselOtska/hypernous/security/advisories/new). Before collecting customer data, establish a response owner, revocation process and notification policy. Do not publish sensitive reports in a public issue.
