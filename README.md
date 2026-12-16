<div align="center">
  <a href="https://marselotska.github.io/hypernous/"><img src="docs/share.png" alt="Hypernous — A mind for your Mac. A sample command is paused for approval." width="920"></a>
  <h1>Hypernous · Υπέρνους</h1>
  <p>A voice and screen assistant for Mac, developed by <a href="https://github.com/MarselOtska">Marsel Otska</a>.</p>
  <p><strong><a href="https://marselotska.github.io/hypernous/#demo">Try the interactive demo</a></strong> · <a href="https://marselotska.github.io/hypernous/#screens">See the interface</a> · <a href="https://github.com/MarselOtska/hypernous/issues/new?template=workflow.yml">Suggest a task</a></p>
</div>

> “Find the latest invoice from Atlas in Mail.”

You remember the client. You don't remember the subject line, the date or which thread had the attachment. Hypernous is a Mac assistant for moments like that. Tell it what you're looking for, follow its pointers, and decide when it can act.

**Public preview.** The [browser demo](https://marselotska.github.io/hypernous/) walks through three scripted examples. It needs no download, microphone, screen access, account or payment. This repository contains the website and product images. The native app is in development for Apple silicon and macOS 14 or later. No public installer is available.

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

## Help shape the next demo

What task do you repeat three times a week? [Suggest one workflow](https://github.com/MarselOtska/hypernous/issues/new?template=workflow.yml) with invented names and data. A good example is “In Mail, find the newest PDF from Atlas and show it to me without sending a reply.”

If you want release notifications, select **Watch → Custom → Releases** on this repository. A star helps other Mac users discover the project.

## About the name

Υπέρνους combines the Greek ὑπέρ (“beyond”) and νοῦς (“mind”). The symbol joins Υ and Π.

The website features an adapted [photograph of Apollo](https://commons.wikimedia.org/wiki/File:Head_Apollo_BM_Sc1547.jpg) by Marie-Lan Nguyen, licensed under [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/). The image was cropped, isolated, recolored and given a digital texture. [Manrope font license](docs/OFL.txt).
