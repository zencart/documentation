---
title: Introduction
description: Introduction to Contributing to Zen Cart 
weight: 1
---


One of the joys of Open Source projects is the collective sharing of knowledge, skill, and creativity ... for the common good of everyone.

To that end, the documentation in this section is here to help you get started contributing to Open Source, specifically to the Zen Cart project. 

But What Can I Offer?
---------------------
Your experiences will be both the same as hundreds of others and yet uniquely yours at the same time. Your own unique perspective, combined with your own creativity, coupled with your skills and experience, mean you have something to offer!

See a bug? Know of an improvement, even if it's tiny? Feel free to share about it!


I'm Scared! This is my first time!
----------------------------------
That's completely understandable. We all started with a sense of excitement and fear all at once. Excitement to be a contributor, and fear that my contribution might be wrong or break something or be rejected. Those are normal feelings but not to worry, all suggestions  get vetted first. 

First things first
------------------
- Sometimes behavior that seems like a bug is actually intended.  It could be the documentation needs to be updated to better explain the behavior.  If you're really not sure, a forum post can be a good place to start. 
- Sure it's a bug?  Open a [Github Issue](/dev/contributing/issues/) to start with, you can get some feedback.  For example, it could be that this issue is fixed in a (possibly not-yet-released) version of Zen Cart that's newer than what you are running.  People might point you to a PR that fixes the issue if one exists.  
- Try to explain the issue in as much detail as you can. **X is broken** is not enough information.  The situation becomes much more clear if you explain the gap between your expectation and the results you go.  For example, "When I do *this series of steps*, I get *result A*, but I think I should get *result B.*"
- Is your idea a brand new feature for Zen Cart?  That's great, but you might be encouraged to do it as a [plugin](/user/plugins/about_plugins/) rather than changing the core code.  There's a reason for this: adding new functionality as an optional plugin rather than incorporating it for all users reduces the support load on the core team.  See [why plugins?](/user/plugins/why_plugins) for more details.  **Please don't start with a PR!**  Instead, open a [Github Discussion](https://github.com/zencart/zencart/discussions) on your idea and see where it goes.
- Reviewing [closed merged PRs](https://github.com/zencart/zencart/pulls?q=is%3Apr+state%3Aclosed+is%3Amerged) can be informative.

Where do I start?
-----------------
It's really as easy as 1-2-3 ...

1. Start with reviewing the [Issues](/dev/contributing/issues) document, as a guide to first steps about exploring the issue further, checking whether it's already being addressed someplace, whether it's a core bug vs a "bugs-me bug", along with how to report the issue to the dev team and community for further discussion using Github Issues or the Zen Cart Support Forum.

  If you're simply "looking for ways to get started", take a look at the existing [Zen Cart Issues on Github](https://github.com/zencart/zencart/issues) for issues that are tagged with "up-for-grabs" or "first-timers-only".

2. If you're going to contribute code, read through the [Github Workflow](/dev/contributing/github_workflow) document to learn more about setting up git and github, cloning the repository, creating a branch in which to make your code changes, and how to submit a Pull Request. 

3. As you start working on your code changes and pull request, review the [Coding Standards](/dev/contributing/coding_standards) guide to ensure that your code matches both the formatting and testing requirements. If you're submitting a new feature and know how to write PHP code tests, please be sure to submit tests with your code.

## Forum Links
New contributors may find these forum links helpful: 

- [How to Contribute to Zen-Cat - Part I XAMPP](https://www.zen-cart.com/showthread.php?228856-How-to-Contribute-to-Zen-Cat-Part-I-XAMPP)
- [How to Contribute to Zen-Cat - Part II xDebug](https://www.zen-cart.com/showthread.php?228857-How-to-Contribute-to-Zen-Cat-Part-II-xDebug)
- [How to Contribute to Zen-Cart - Part III PHP](https://www.zen-cart.com/showthread.php?228858-How-to-Contribute-to-Zen-Cart-Part-III-PHP)



