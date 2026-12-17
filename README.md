<div align="center">
  <a href="https://marselotska.github.io/hypernous/"><img src="docs/share.png" alt="Hypernous — A mind for your Mac. A sample command is paused for approval." width="920"></a>
  <h1>Hypernous · Υπέρνους</h1>
  <p><strong>An independent, open-source alternative to OpenAI Skydive for Mac.</strong></p>
  <p>Developed by <a href="https://github.com/MarselOtska">Marsel Otska</a> · Voice + screen control · Bring your own model</p>
  <p><strong><a href="https://marselotska.github.io/hypernous/#demo">Try the browser demo</a></strong> · <a href="#build-on-your-mac">Build on your Mac</a> · <a href="https://github.com/MarselOtska/hypernous/issues/new?template=workflow.yml">Suggest a workflow</a> · <a href="https://marselotska.github.io/hypernous/#contact">Hire Marsel</a></p>
</div>

> “Find the latest invoice from Atlas in Mail.”

You remember the client. You don't remember the subject line or which thread had the attachment. Ask Hypernous by voice or text. Have it point out the next click, preview a plan, or let it act in the app you select.

**Start in 20 seconds.** [Try three simulated commands](https://marselotska.github.io/hypernous/#demo) without installing anything, connecting a model or sharing your screen. The screenshots below show the actual native interface with sample data.

## Why Hypernous?

[OpenAI Skydive](https://openai.com/index/meet-skydive/) brings voice and desktop control to the ChatGPT Mac app. Hypernous takes an independent approach. Use Ollama for local models or connect a cloud provider such as OpenAI, Anthropic or OpenRouter. Inspect the [action checks](src/hypernous/safety/) and build the [native Swift client](app/Sources/HypernousApp/) yourself.

Hypernous builds on the MIT-licensed work of the [original contributors](LICENSE). It is unaffiliated with OpenAI. The developer beta is ad-hoc signed and has not been notarized by Apple. No speed or feature parity is implied.

## See what the assistant sees

<table>
<tr><td width="35%" rowspan="2" valign="top"><a href="docs/screens/popover.png"><img alt="The Hypernous command panel pauses a sample search for approval" src="docs/screens/popover.png"></a><br><strong>Commands</strong> · Check the next step or stop the run.</td>
<td valign="top"><a href="docs/screens/history.png"><img alt="Task history with timings for individual actions" src="docs/screens/history.png"></a><br><strong>History</strong> · Review the steps behind a result.</td></tr>
<tr><td valign="top"><a href="docs/screens/settings.png"><img alt="Hypernous settings showing available input modes" src="docs/screens/settings.png"></a><br><strong>Settings</strong> · Choose when the assistant can act.</td></tr>
</table>

These are actual app views populated with sample tasks. Select an image for a full-size view.

## How the native app works

- **Guide** points to the relevant control. You click.
- **Dry-run** previews a plan without posting inputs. A configured model may still receive content.
- **Background** can act in an app while you keep your pointer.
- **Drive** uses the mouse and keyboard after you enable it. Press **Esc twice within one second** to stop.

Fresh installations start in Guide with one-app sharing. Memory and saving task history start off. Depending on your configuration, providers can receive screen images, app text and audio. [Read about privacy and security](SECURITY.md).

## Download the Mac beta

[Get Hypernous v0.2.0-beta.3 and SHA256SUMS](https://github.com/MarselOtska/hypernous/releases/tag/v0.2.0-beta.3) · Apple silicon · macOS 14+

The disk image includes the Python service. This is a developer prerelease without a Developer ID signature or Apple notarization. macOS may block it. Keep your security settings enabled. If the beta is blocked, try the [browser demo](https://marselotska.github.io/hypernous/#demo) or build from source. Check the release notes before granting permissions.

## Build on your Mac

Use an Apple silicon Mac running macOS 14 or later, Swift 6 with the Command Line Tools, and Python 3.12 or 3.13 (or [uv](https://docs.astral.sh/uv/)). Review [the setup script](scripts/install.sh) and [security notes](SECURITY.md) before running local code.

```sh
git clone https://github.com/MarselOtska/hypernous.git
cd hypernous
./scripts/install.sh --debug
open app/build/Hypernous.app
```

Setup installs dependencies in a local virtual environment and records the service location in your Hypernous application support directory. The local build is ad-hoc signed. Start with **Demo** and synthetic data. Review the disclosure before granting any permissions. Never put keys in an issue, a commit or a screen recording.

**Technology stack** · Swift and SwiftUI for macOS, Python for model orchestration, Rust for shared components and experimental clients, and HTML, CSS and JavaScript for the [interactive website](docs/).

| Explore the source | What lives there |
| --- | --- |
| [Mac app](app/) | Swift interface, capture, input and on-device controls |
| [Python service](src/hypernous/) | Planning, provider adapters and action checks |
| [Protocol](protocol/) | Shared message formats |
| [Additional clients](clients/) | Rust components and experimental Windows and Linux code |
| [Python tests](tests/) and [Swift tests](app/Tests/) | Reproducible checks for behavior and safety |

For local checks, run `app/scripts/test.sh`. With development dependencies installed, run `.venv/bin/python -m pytest`. See [the security review](SECURITY-REVIEW.md) for known limits. The release templates in this repository are inactive.

## Work with Marsel Otska

I build native macOS apps with SwiftUI, Python services for AI agents, and responsive web interfaces. I’m available for product engineering roles and freelance projects.

[Contact me directly](https://marselotska.github.io/hypernous/#contact) · [Connect on LinkedIn](https://www.linkedin.com/in/marselotska/)

Please keep client details and recruiting conversations out of public issues.

## Help shape the next demo

What task do you repeat three times a week? [Suggest one workflow](https://github.com/MarselOtska/hypernous/issues/new?template=workflow.yml) with invented names and data. A good example is “In Mail, find the newest PDF from Atlas and show it to me without sending a reply.”

If you want release notifications, select **Watch → Custom → Releases** on this repository. A star helps other Mac users discover the project.

## About the name

Υπέρνους combines the Greek ὑπέρ (“beyond”) and νοῦς (“mind”). The symbol joins Υ and Π.

The website features an adapted [photograph of Apollo](https://commons.wikimedia.org/wiki/File:Head_Apollo_BM_Sc1547.jpg) by Marie-Lan Nguyen, licensed under [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/). The image was cropped, isolated, recolored and given a digital texture. [Manrope font license](docs/OFL.txt).


## License

The application code is distributed under the [MIT license](LICENSE). Keep the copyright and permission notice in redistributed copies. The font and adapted photograph have their own licenses listed above.
