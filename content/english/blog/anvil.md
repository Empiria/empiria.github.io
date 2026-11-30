---
title: "Why we build with Anvil"
date: 2024-07-06T11:13:38+01:00
lastmod: 2026-11-30
categories:
  - Python
  - Web Development
author: Owen
---
We first came across [Anvil](https://anvil.works/) at PyCon UK in 2017, where they were one of the sponsors. I was one of the organisers that year, as I was for several others, and I always make a point of visiting every sponsor's stand and finding out what they do. That's how I met Anvil, and we've been building web applications with it ever since.

Since then we've recommended it to several clients, taken on projects for organisations that were already using it and become fairly involved in the community around it. I thought it was worth explaining why, because the reasons are as much about how our clients' contracts work as about the technology.

## What Anvil is

Anvil is a platform for building web applications entirely in Python. You write the code that runs in the browser and the code that runs on the server in the same language, in the same project, and Anvil looks after the rest: the web server, the database, user accounts, email and the hosting itself.

It has a visual designer for laying out pages, and these days you can also write the pages as ordinary HTML templates, which is how we tend to work now. Either way, it isn't a low-code tool. You need to be comfortable writing Python, and I think that's a good thing, because the application ends up as real code that a developer can read, test and change.

## What it saves us from

In my experience, a lot of the effort in a typical web project goes on things the client never sees. Someone has to choose a front-end framework, set up a server, configure a database, wire up a build pipeline and keep all of it patched. With Anvil, almost all of that has already been done, so the time goes on the application itself.

That doesn't mean everything is taken care of. Anvil gives us the tools for security, but deciding who can see and change what is still our job, and we check it on the server for every request. What it does mean is that a small team can build something substantial without spending half the budget on plumbing.

When the Python layer gets in the way, we can step outside it. We can write our own JavaScript, HTML or CSS, or wrap a JavaScript library as a component. On a plan with its own dedicated database, we can work with the database directly too. In seven years I can't think of many times we've been stuck because the platform wouldn't let us do something.

## Who owns the application

This is the part I think matters most, and it's the reason we keep recommending Anvil to clients.

When we build an application on Anvil, the client owns it. The code lives in their Anvil account and in their own git repository. The client has a contract with Anvil for hosting and support, and that's how the application is kept running and maintained once we've handed it over. We build the application; we don't sit in the middle of it afterwards.

That suits both sides. We aren't on call at three in the morning for a server we don't run, and the client isn't dependent on us to keep their business going. If they want to bring in another developer, or build up their own team, they can. The application is standard Python, and there's nothing of ours they'd need to unpick.

There's also a safety net. Anvil's runtime is [open source](https://github.com/anvil-works/anvil-runtime), so an Anvil application isn't tied to Anvil's hosting. We run our clients' applications on our own machines with the open-source app server every day, for development and testing, and the same server could host them in production if a client ever needed it to.

## Our part in the community

Over the years we've put a fair amount back. I co-created [Anvil Extras](https://github.com/anvilistas/anvil-extras) with Stu Cork, as a library of components and tools that many Anvil applications now depend on. Several of the things it introduced, such as routing between pages and a way of storing data in classes, later turned up as part of Anvil itself, which is about the best outcome a library like that can hope for.

We also speak at the Anvil User Group when we have something worth showing. This year that's included how we give AI coding agents a memory of past projects, a mobile game Thomas built and how we turn a designer's mockup into an Anvil app that matches it pixel for pixel.

## Is it right for you?

Probably not for everything. If your team is already committed to a JavaScript framework, or you need to run in an environment that can't use Anvil's hosting or a self-hosted app server, there may be a better fit, and we'd tell you so.

But if you're building a bespoke business application, or you already have one on Anvil that's grown harder to change than it should be, I think it's well worth a look.
