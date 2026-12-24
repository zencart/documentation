---
title: Using GitHub for Plugin Source and Documentation
description: Managing plugin source code and documentation on GitHub
category: plugins
weight: 90
---

Your plugins are submitted to the Plugins Library to make them accessible to Zen Cart users, but you may wish to consider taking an additional steps, and put your plugin under source control on Github.com.

There are a number of advantages to doing this: 

- Other developers can help you by submitting PRs and fixes.
- You can use your Github repo as evidence for your skills when talking to hiring managers and clients. 
- Github provides a per-repo Wiki that can be used for the creation of documentation.  Creating your documentation this way means it's easily sharable among collaborators and users.  

Examples of best-in-class Github repos that feature documentation are: 

- [Bootstrap Template](https://github.com/lat9/ZCA-Bootstrap-Template)
- [UPS Oauth](https://github.com/lat9/upsoauth)
- [PayPal RESTful API Payment Module](https://github.com/lat9/paypalr)

Clicking the "Wiki" link at the top of any of these repos will show you examples of plugin documentation.


## GitHub Links in Support Threads

Your GitHub repo is a tool for developers. Your plugin's support thread is for store owners, and the copy of your plugin that store owners should be installing is the one in the Plugins Library, because that is the version that has been through submission testing.

For that reason, **posting GitHub links in your plugin's support thread is not suggested.** 

- A repo's default branch often contains work in progress that has not been tested or released. 
- A store owner who installs from GitHub may be running code that no one else in the thread has, which makes support harder for everyone. 
- Support for the plugin should take place on the Zen Cart forum, not in GitHub issues.  See the [plugin submission rules](/dev/plugins/rules/) for details on support threads and download links.

When someone needs the plugin, point them to its Plugins Library page.

### If You Do Post a GitHub Link

There are times when a GitHub link is useful in a thread, such as asking a user to test a fix before it is submitted, or pointing another developer at a specific commit. If you do post one, a disclaimer is required in the same post.  The disclaimer must make clear that: 

- The code on GitHub may be in development and has not been reviewed or tested by the Zen Cart team.
- The supported release is the one in the Plugins Library.
- Anyone using the GitHub version does so at their own risk and should test on a non-production copy of their store first.

An example: 

> This link is to the plugin's GitHub repository, which may contain untested, in-development code. The tested release is the one in the Zen Cart Plugins Library. Use the GitHub version at your own risk, and never on a live store without testing first.
