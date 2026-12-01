---
title: "Why I use VDO Ninja for video calling and screen sharing"
description: "Why Thomas uses VDO.Ninja for calls with other developers, and the URL settings he starts from."
date: 2024-09-30
author: "Thomas"
url: /blog/vdo_ninja/
aliases:
  - /en/blog/vdo_ninja/
  - /why-i-use-vdo-ninja-for-video-calling-and-screen-sharing/
  - /en/why-i-use-vdo-ninja-for-video-calling-and-screen-sharing/
---
When working remotely, it helps to have a reliable video calling and screen-sharing tool that suits a technical environment. For internal calls with other developers, pair programming sessions and the occasional client meeting, VDO.Ninja has become the tool I reach for first.

## Peer-to-peer connections

One of the main reasons I prefer VDO.Ninja over other platforms is its peer-to-peer design. Many video conferencing tools route calls through centralised servers, which can add lag, raise data privacy questions and introduce connection problems. VDO.Ninja connects participants directly, which in my experience helps with latency.

That matters when I'm pair programming or doing a code review, because delays in voice and video can lead to awkward communication breakdowns. It also gives me some comfort that our conversations aren't routed through third-party servers, so the data stays between the participants.

Even when we use rooms, which let several people join a call, VDO.Ninja still makes peer-to-peer connections. The quality hasn't degraded noticeably for me with several developers or clients on the line.

## Screen sharing for technical work

VDO.Ninja is also good at screen sharing, and that's the feature I rely on most. Whether I'm walking through code with a colleague or troubleshooting a bug, a clear shared screen is invaluable. Some tools struggle with clarity, especially with ultrawide monitors or text-heavy screens, and VDO.Ninja has handled both well for me.

I often have several code windows, terminals and design previews open on an ultrawide display. With VDO.Ninja the person on the other side can see them clearly, and the resolution is sharp enough that code is readable without zooming in.

## Customising it with URL parameters

VDO.Ninja is customisable through URL parameters. These are the ones I use most, and why:

- `room=YourRoomName` creates a dedicated room that I can share with teammates or clients. It suits recurring meetings and ad-hoc sessions.
- `ssq=-1` and `sharperscreen` ask for the highest possible screen-sharing quality, which matters when we're discussing detailed code or designs.
- `rbr=50000`, `trb=50000` and `crb` control the receive and transmit bitrates. Setting them to 50,000 kbps keeps compression artefacts low, so what I see on my screen is close to what others see.
- `codec=av1,vp9,vp8,h264` sets the order of preferred video codecs. I list the higher-quality, more CPU-intensive codecs first, so they're used when the browser and hardware support them.
- `q=0` sets the video quality to maximum.

Together these make up the default URL I use for video calls:

```
https://vdo.ninja/?room=YourRoomName&ssq=-1&sharperscreen&rbr=50000&trb=50000&crb&codec=av1,vp9,vp8,h264&q=0
```

## Simple and lightweight

VDO.Ninja doesn't come with the extra features of many other video conferencing tools. It concentrates on high-quality, low-latency calls and screen sharing. It runs in the browser, so it works across operating systems without an installation, which makes it quick to set up a meeting with people who use different platforms.

## Conclusion

The peer-to-peer design, browser-based approach and adjustable settings make VDO.Ninja a good fit for the real-time communication I do. It's flexible, and it's now the only video conferencing software I use.
