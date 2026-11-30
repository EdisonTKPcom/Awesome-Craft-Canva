<div align="center">

# Awesome Craft Canva [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.

<img src="assets/craft-canva.svg" alt="Pixel-art dusk workshop with a design canvas on a stand, a colour palette and typography blocks on a workbench, labelled CRAFT CANVA" width="100%">

![Tools](https://img.shields.io/badge/tools-29-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-7-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-509.1k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Canva?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Canva/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Canva?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Canva/commits/main)

</div>

The Canva design platform itself is a proprietary service and is not an entry. This list covers official developer starter kits, CLI and automation tooling, agent skills, community Connect API and MCP integrations, and open-source Canva-style design editors, canvas libraries and programmatic graphics tools. Descriptions come from each project's own README, or from in-repo documentation when the README only points there. Several official starter kits use a custom Canva licence, which is not an OSI licence and only allows use on the Canva platform to build apps offered to end-users there; those are flagged in the entry text. The official Canva CLI npm package and Canva's hosted MCP server are not open-source entries; the public Canva CLI issue-tracker repository is listed with that limit noted. Interface design apps such as Penpot, Graphite, DesignCraft, DeckCraft and FigCraft are also listed in Awesome Craft Creative. Excalidraw and tldraw are also listed in Awesome Craft DesignSystem. Traditional desktop editors such as Inkscape, GIMP, Krita and Scribus stay on the Creative list. Website builders already listed in Awesome Craft DesignSystem are not repeated here. Photopea, Lunacy and the Polotno SDK are not open source and are not listed. Internal Canva organisation forks of unrelated infrastructure are not listed. Tools that scrape or bypass Canva Pro or paid assets are not listed. Every GitHub entry below was checked on 2026-11-27.

## Contents

- [Dashboard](#dashboard)
- [Official Apps SDK, Connect API and CLI](#official-apps-sdk-connect-api-and-cli)
- [Official skills and MCP clients](#official-skills-and-mcp-clients)
- [Community Connect API and MCP](#community-connect-api-and-mcp)
- [Open design editors and alternatives](#open-design-editors-and-alternatives)
- [Canvas libraries and editor SDKs](#canvas-libraries-and-editor-sdks)
- [Browser image and SVG editors](#browser-image-and-svg-editors)
- [Templating and programmatic graphics](#templating-and-programmatic-graphics)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">29</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">7</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">509.1k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">58.5k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">19/29</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">4</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-27. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-27. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-27. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">509.1k</span>) and combined forks (<span class="ev-est">58.5k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (29 of 29 entries for stars, 29 of 29 for forks).
- Pushed in the last 30 days (<span class="ev-est">19/29</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-28. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Excalidraw</b></td><td>Canvas libraries and editor SDKs</td><td align="right"><span class="ev-fact">136.4k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>OpenDesign</b></td><td>Open design editors and alternatives</td><td align="right"><span class="ev-fact">109.8k</span></td><td><code>████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Penpot</b></td><td>Open design editors and alternatives</td><td align="right"><span class="ev-fact">62.8k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">4</td><td><b>tldraw</b></td><td>Canvas libraries and editor SDKs</td><td align="right"><span class="ev-fact">51.6k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">5</td><td><b>Fabric.js</b></td><td>Canvas libraries and editor SDKs</td><td align="right"><span class="ev-fact">31.6k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">6</td><td><b>Graphite</b></td><td>Open design editors and alternatives</td><td align="right"><span class="ev-fact">28.1k</span></td><td><code>████</code></td></tr>
<tr><td align="center">7</td><td><b>Konva</b></td><td>Canvas libraries and editor SDKs</td><td align="right"><span class="ev-fact">15.0k</span></td><td><code>██</code></td></tr>
<tr><td align="center">8</td><td><b>Satori</b></td><td>Templating and programmatic graphics</td><td align="right"><span class="ev-fact">14.2k</span></td><td><code>██</code></td></tr>
<tr><td align="center">9</td><td><b>OpenPencil</b></td><td>Open design editors and alternatives</td><td align="right"><span class="ev-fact">10.2k</span></td><td><code>█</code></td></tr>
<tr><td align="center">10</td><td><b>SVGEdit</b></td><td>Browser image and SVG editors</td><td align="right"><span class="ev-fact">7.9k</span></td><td><code>█</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Official Apps SDK, Connect API and CLI" : 559
    "Official skills and MCP clients" : 210
    "Community Connect API and MCP" : 7
    "Open design editors and alternatives" : 229583
    "Canvas libraries and editor SDKs" : 236596
    "Browser image and SVG editors" : 14429
    "Templating and programmatic graphics" : 27740
```

### Licences

![MIT](https://img.shields.io/badge/MIT-9-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-7-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-6-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-4-64748b?style=flat-square) ![MPL-2.0](https://img.shields.io/badge/MPL--2.0-3-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you depend on it. The official Canva starter-kit licence is not OSI-approved and restricts use to the Canva platform. Mixed-licence repositories, other non-OSI licences, issue trackers with no source, hosted-only services, deprecated, archived and stale projects are flagged in the entry text.

## Official Apps SDK, Connect API and CLI

Official starter kits, the public CLI issue tracker, an n8n node, and a kit for coding agents. The Canva design platform itself is not an entry. Several starter kits use a custom Canva licence, flagged below. The Canva CLI source is not public.


- [Canva Apps SDK starter kit](https://github.com/canva-sdks/canva-apps-sdk-starter-kit) - A boilerplate and examples for building apps on Canva's app development platform, including TypeScript and React samples. The licence file is a custom Canva licence, which is not an OSI licence and only allows use on the Canva platform to build apps offered to end-users on that platform. ![Stars](https://img.shields.io/github/stars/canva-sdks/canva-apps-sdk-starter-kit?style=flat-square&label=%E2%AD%90)
- [Canva CLI](https://github.com/canva-sdks/canva-cli) - A public issue tracker for the official Canva CLI npm package, Canva's command-line tool for building apps and integrations. This repository does not contain the CLI source, and no licence file is present. The Canva Dev MCP server is started from this npm package rather than from a public source tree. This snapshot last saw a push on 2025-04-28. Stale: last push 2025-04-28, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/canva-sdks/canva-cli?style=flat-square&label=%E2%AD%90)
- [Canva Connect API starter kit](https://github.com/canva-sdks/canva-connect-api-starter-kit) - OpenAPI specifications for the Canva Connect API, a generated TypeScript client, and a demo ecommerce web application. The README says Canva does not publish official client SDKs, and that the OpenAPI spec can be used to generate clients. The licence file is a custom Canva licence, which is not an OSI licence and only allows use on the Canva platform to build apps offered to end-users on that platform. ![Stars](https://img.shields.io/github/stars/canva-sdks/canva-connect-api-starter-kit?style=flat-square&label=%E2%AD%90)
- [Canva Developer Agent Kit](https://github.com/canva-sdks/canva-developer-agent-kit) - Skills, templates, recipes and examples for coding agents that integrate Canva as a design infrastructure layer through the Canva Developers SDK and Canva MCP. No licence file is present in the tree, so treat it as a reference only until a licence is added. ![Stars](https://img.shields.io/github/stars/canva-sdks/canva-developer-agent-kit?style=flat-square&label=%E2%AD%90)
- [n8n-nodes-canva](https://github.com/canva-sdks/n8n-nodes-canva) - An official n8n community node that uses the Canva REST APIs, formerly the Connect API, to create, autofill and export designs, manage assets and folders, and call Canva AI features. package.json records an MIT licence, and no licence file was found in the tree. ![Stars](https://img.shields.io/github/stars/canva-sdks/n8n-nodes-canva?style=flat-square&label=%E2%AD%90)

## Official skills and MCP clients

Official skills and a Gemini CLI extension that talk to Canva's hosted MCP server. That hosted server is not an open-source entry.


- [Canva Gemini extension](https://github.com/canva-sdks/canva-gemini-extension) - A Gemini CLI extension that connects to Canva's hosted Model Context Protocol server, so an assistant can create and manage designs and brand templates. The repository is a thin extension config, the hosted MCP server itself is not an open-source entry, no licence file is present in the tree, and this snapshot last saw a push on 2025-10-14. Stale: last push 2025-10-14, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/canva-sdks/canva-gemini-extension?style=flat-square&label=%E2%AD%90)
- [Canva Skills](https://github.com/canva-sdks/canva-skills) - Agent skills for working with Canva designs, packaged as a marketplace-style plugin for Claude, Cursor, Codex and Antigravity, and registered with Canva's hosted MCP server. ![Stars](https://img.shields.io/github/stars/canva-sdks/canva-skills?style=flat-square&label=%E2%AD%90)

## Community Connect API and MCP

Unofficial community integrations for the Canva Connect API. These are not official Canva software.


- [Peta MCP Servers](https://github.com/dunialabs/mcp-servers) - A collection of Model Context Protocol servers, including an MCP server for Canva Connect API v1 that can create and manage designs, assets, folders, exports, imports and brand templates. This is a community project and is not official Canva software. ![Stars](https://img.shields.io/github/stars/dunialabs/mcp-servers?style=flat-square&label=%E2%AD%90)

## Open design editors and alternatives

Open-source design editors and Canva-style alternatives. Penpot, Graphite, DesignCraft, DeckCraft and FigCraft are also listed in Awesome Craft Creative. Traditional desktop editors such as Inkscape, GIMP, Krita and Scribus stay on that list.


- [DeckCraft](https://github.com/storytold/deckcraft) - An open-source presentation and slide designer, built in pure Rust. The source is dual-licensed under the MIT licence or the Apache License 2.0. ![Stars](https://img.shields.io/github/stars/storytold/deckcraft?style=flat-square&label=%E2%AD%90)
- [DesignCraft](https://github.com/storytold/designcraft) - An open-source desktop publishing and page layout studio, built in pure Rust. The source is dual-licensed under the MIT licence or the Apache License 2.0. ![Stars](https://img.shields.io/github/stars/storytold/designcraft?style=flat-square&label=%E2%AD%90)
- [Doory](https://github.com/shaongitbd/doory) - A design editor that runs in the browser for posters, social posts, stories, slides, invitations, resumes, thumbnails and business cards, with export to PNG, JPG, SVG, PDF, MP4 or GIF. The licence file is a PGP-signed Attribution Assurance License, which is an OSI licence that requires attribution. ![Stars](https://img.shields.io/github/stars/shaongitbd/doory?style=flat-square&label=%E2%AD%90)
- [FigCraft](https://github.com/storytold/figcraft) - An open-source interface design and prototyping app, built in pure Rust. The source is dual-licensed under the MIT licence or the Apache License 2.0. ![Stars](https://img.shields.io/github/stars/storytold/figcraft?style=flat-square&label=%E2%AD%90)
- [Graphite](https://github.com/GraphiteEditor/Graphite) - A free, open-source vector and raster graphics engine, currently in alpha, with a nondestructive workflow that combines layer-based compositing with node-based generative design. The source is dual-licensed under the MIT licence or the Apache License 2.0. ![Stars](https://img.shields.io/github/stars/GraphiteEditor/Graphite?style=flat-square&label=%E2%AD%90)
- [OpenDesign](https://github.com/nexu-io/open-design) - A collaborative AI design agent workspace: start with a brief, then use a coding agent or OpenDesign Cloud to create a prototype that follows a design system, with skills, design templates, design systems and plugins. ![Stars](https://img.shields.io/github/stars/nexu-io/open-design?style=flat-square&label=%E2%AD%90)
- [OpenPencil](https://github.com/open-pencil/open-pencil) - An open-source design editor that opens .fig and .pen design files, includes built-in AI, and ships as a programmable toolkit with a headless Vue SDK for building custom editors. The README marks it as in active development. The editor is MIT-licensed, except OpenPencil Cloud, which the README says is licensed under Apache 2.0. ![Stars](https://img.shields.io/github/stars/open-pencil/open-pencil?style=flat-square&label=%E2%AD%90)
- [Penpot](https://github.com/penpot/penpot) - An open-source design platform for teams that build digital products, designed for self-hosting or use in the browser. ![Stars](https://img.shields.io/github/stars/penpot/penpot?style=flat-square&label=%E2%AD%90)

## Canvas libraries and editor SDKs

Canvas engines and SDKs used to build design editors and whiteboards. Excalidraw and tldraw are also listed in Awesome Craft DesignSystem. tldraw uses a custom source-available licence rather than an OSI licence, flagged below.


- [Excalidraw](https://github.com/excalidraw/excalidraw) - An open-source virtual hand-drawn style whiteboard, collaborative and end-to-end encrypted. ![Stars](https://img.shields.io/github/stars/excalidraw/excalidraw?style=flat-square&label=%E2%AD%90)
- [Fabric.js](https://github.com/fabricjs/fabric.js) - A simple and powerful JavaScript HTML5 canvas library. ![Stars](https://img.shields.io/github/stars/fabricjs/fabric.js?style=flat-square&label=%E2%AD%90)
- [Konva](https://github.com/konvajs/konva) - An open-source 2D canvas framework for interactive graphics, used for design editors, whiteboards, diagrams, annotations, maps and other visual tools. GitHub reports no standard SPDX licence; the licence file is an MIT licence. ![Stars](https://img.shields.io/github/stars/konvajs/konva?style=flat-square&label=%E2%AD%90)
- [Pikaso](https://github.com/pikasojs/pikaso) - A seamless, fully typed and fully tested HTML5 canvas library. ![Stars](https://img.shields.io/github/stars/pikasojs/pikaso?style=flat-square&label=%E2%AD%90)
- [React Design Editor](https://github.com/salgum1114/react-design-editor) - A React module for image composition similar to PowerPoint, and for business-process modelling, built with Fabric.js and Ant Design. ![Stars](https://img.shields.io/github/stars/salgum1114/react-design-editor?style=flat-square&label=%E2%AD%90)
- [tldraw](https://github.com/tldraw/tldraw) - An SDK for building infinite canvas apps in React, including a default whiteboarding tool set. It is source-available under a custom tldraw licence rather than an OSI licence: the licence allows use in development environments, and production use requires a trial or commercial licence. GitHub reports no standard SPDX licence. ![Stars](https://img.shields.io/github/stars/tldraw/tldraw?style=flat-square&label=%E2%AD%90)

## Browser image and SVG editors

In-browser raster and SVG editors. Photopea is not open source and is not listed.


- [Method Draw](https://github.com/methodofaction/Method-Draw) - A web-based vector drawing application that aims to provide a simple SVG editor experience. This snapshot last saw a push on 2022-12-14. Stale: last push 2024-05-07, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/methodofaction/Method-Draw?style=flat-square&label=%E2%AD%90)
- [miniPaint](https://github.com/viliusle/miniPaint) - An online image editor that runs in the browser using HTML5, with layers and filters, and does not send images to a server. The licence file is MIT-LICENSE.txt. ![Stars](https://img.shields.io/github/stars/viliusle/miniPaint?style=flat-square&label=%E2%AD%90)
- [SVGEdit](https://github.com/SVG-Edit/svgedit) - A fast, web-based, JavaScript-driven SVG drawing editor that works in any modern browser, built on the @svgedit/svgcanvas library. The licence file is LICENSE-MIT.txt. ![Stars](https://img.shields.io/github/stars/SVG-Edit/svgedit?style=flat-square&label=%E2%AD%90)

## Templating and programmatic graphics

Libraries that turn HTML, CSS, SVG or the DOM into images, including tools used to render Open Graph cards and other designed output.


- [html-to-image](https://github.com/bubkoo/html-to-image) - A library that generates an image from a DOM node using HTML5 canvas and SVG. ![Stars](https://img.shields.io/github/stars/bubkoo/html-to-image?style=flat-square&label=%E2%AD%90)
- [resvg](https://github.com/linebender/resvg) - An SVG rendering library that can be used as a Rust library, a C library, or a CLI to render static SVG files. The GitHub project now lives at linebender/resvg. The source is dual-licensed under the MIT licence or the Apache License 2.0. ![Stars](https://img.shields.io/github/stars/linebender/resvg?style=flat-square&label=%E2%AD%90)
- [resvg-js](https://github.com/thx/resvg-js) - A high-performance SVG renderer and toolkit, powered by the Rust resvg library, with a Node.js backend using napi-rs. ![Stars](https://img.shields.io/github/stars/thx/resvg-js?style=flat-square&label=%E2%AD%90)
- [Satori](https://github.com/vercel/satori) - A library that converts HTML and CSS to SVG. The README points to Vercel's Open Graph image generation documentation, including Next.js examples that use this library, for generating PNG social cards. ![Stars](https://img.shields.io/github/stars/vercel/satori?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin tools, including full nodes, wallets, libraries, and related infrastructure.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware. Neuralink device firmware is not open source.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software. This list does not claim that unidentified sightings are extraterrestrial.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Canva&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Canva&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
