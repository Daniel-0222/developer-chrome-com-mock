# Target Site Specification: developer.chrome.com

## Site Overview

developer.chrome.com is Google's official developer documentation hub for the Chrome platform. It serves as the central resource for web developers building on Chrome technologies, covering browser APIs, Chrome Extensions, DevTools, Chrome Web Store publishing, and web platform features. The site provides comprehensive documentation, tutorials, API references, blog posts, and release notes for the Chrome ecosystem.

---

## Navigation Structure

### Top Navigation Bar

- **Left side:**
  - Chrome for Developers logo (icon + wordmark) linking to homepage
  - Primary navigation links:
    - **Docs** (dropdown with sub-sections: Web Platform, Extensions, DevTools, Chrome OS, Web Store)
    - **Blog**
    - **Release Notes**
    - **Extensions** (direct link to extensions documentation)
- **Right side:**
  - Search icon / search bar (expandable)
  - Dark/light mode toggle button (sun/moon icon)
  - Language selector (optional)
  - External link to Chrome status / chromestatus.com

### Mobile Navigation

- Hamburger menu icon replacing primary nav links
- Slide-out drawer navigation with all sections
- Search icon remains visible
- Dark/light mode toggle accessible in drawer

---

## Main Pages

### Homepage (`/`)

- **Hero section:**
  - Large tagline: "Build with Chrome" or "Chrome for Developers"
  - Subtitle describing the platform's purpose
  - Primary CTA button (e.g., "Get Started" or "Explore Docs")
  - Optional hero illustration or animation
- **Featured content cards:**
  - Grid of 3-4 cards highlighting recent/important content
  - Each card has: thumbnail/icon, title, short description, link
  - Topics may include: latest Chrome release, featured extension tutorial, new API announcement
- **Quick links section:**
  - Icon-based grid linking to major sections:
    - Extensions
    - DevTools
    - Web Platform
    - Chrome Web Store
    - Release Notes
    - Blog
- **Recent blog posts:**
  - 3-4 latest blog post previews
  - "View all posts" link to blog listing
- **Footer:**
  - Links organized in columns: Docs, Connect, Contribute, Terms
  - Google branding and copyright
  - Social media links (Twitter/X, YouTube, GitHub)

### Documentation Landing (`/docs`)

- **Page title:** "Documentation"
- **Category grid:**
  - Card-based layout with major documentation categories:
    - **Web Platform** - Web APIs, standards, best practices
    - **Extensions** - Chrome Extension development
    - **DevTools** - Chrome DevTools usage and customization
    - **Chrome OS** - Chrome OS specific development
    - **Web Store** - Publishing to Chrome Web Store
    - **Privacy Sandbox** - Privacy-preserving APIs
    - **Lighthouse** - Performance auditing
  - Each card includes: icon, title, brief description, link to section
- **Left sidebar:** Not present on landing; appears on sub-pages
- **Breadcrumb:** Home > Docs

### Extensions Documentation (`/docs/extensions`)

- **Left sidebar navigation:**
  - Collapsible section groups:
    - Getting Started
    - Develop (with sub-items: Manifest, Architecture, API Reference, etc.)
    - Distribute (Chrome Web Store, policies)
    - Migrate (migration guides between manifest versions)
    - Samples
    - Reference
  - Active page highlighted, current section expanded
- **Main content area:**
  - Page title: "Chrome Extensions"
  - Overview text explaining extensions
  - Quick start links
  - Featured guides grid
- **Right sidebar:** Table of contents for current page (on-page headings)
- **Breadcrumb:** Home > Docs > Extensions

### Extensions API Reference (`/docs/extensions/reference/api`)

- **Left sidebar:** Same as extensions docs, with "API Reference" highlighted
- **Main content:**
  - Page title: "API Reference"
  - Alphabetical or categorized listing of all `chrome.*` APIs
  - Each entry shows:
    - API name (e.g., `chrome.tabs`, `chrome.runtime`, `chrome.storage`)
    - Brief one-line description
    - Link to full API documentation
  - APIs may be grouped by category:
    - Browser Interaction (tabs, windows, bookmarks, history)
    - Extension Management (runtime, management, permissions)
    - Content & UI (action, contextMenus, notifications)
    - Storage & Data (storage, cookies)
    - Networking (webRequest, declarativeNetRequest)
    - DevTools (devtools.inspectedWindow, devtools.network, devtools.panels)
- **Individual API page** (e.g., `/docs/extensions/reference/api/tabs`):
  - API name as title
  - Description and permissions required
  - Manifest keys needed
  - Types section with type definitions
  - Methods section with signature, parameters, return type, description
  - Events section with event details
  - Code examples with syntax highlighting
  - Version availability badges

### DevTools Documentation (`/docs/devtools`)

- **Left sidebar navigation:**
  - Overview
  - Open DevTools
  - Panels: Elements, Console, Sources, Network, Performance, Memory, Application, Security, Lighthouse
  - Customization
  - Remote debugging
  - DevTools for beginners
- **Main content:** Panel-specific documentation with screenshots, instructions, code examples
- **Breadcrumb:** Home > Docs > DevTools

### Chrome Web Store Documentation (`/docs/webstore`)

- **Left sidebar navigation:**
  - Overview
  - Publish
  - Best practices
  - Policies / Program policies
  - Troubleshooting
  - Discovery & Ranking
- **Main content:** Publishing guides, policy documentation, best practices
- **Breadcrumb:** Home > Docs > Web Store

### Blog Listing (`/blog`)

- **Page title:** "Blog"
- **Filter/tag bar:**
  - Horizontal scrollable list of tags/categories:
    - All, Extensions, DevTools, Web Platform, Privacy Sandbox, Chrome Releases, CSS, JavaScript, Performance, Security
  - Active filter highlighted
- **Post listing:**
  - Card or list layout of blog posts
  - Each post shows: title, author, date, short excerpt/description, tags, optional thumbnail
  - Reverse chronological order (newest first)
- **Pagination:**
  - Page numbers or "Load more" button at bottom
  - Showing count (e.g., "Showing 1-10 of 150 posts")

### Individual Blog Post (`/blog/{slug}`)

- **Layout:**
  - Full-width header area with post title, author info (name, avatar), publication date, reading time estimate
  - Tags/categories displayed as chips
  - Main content area centered, max-width for readability (~700-800px)
  - Rendered markdown content with:
    - Headings (h2-h4)
    - Paragraphs
    - Code blocks with syntax highlighting and copy button
    - Inline code
    - Images with captions
    - Blockquotes
    - Ordered/unordered lists
    - Tables
    - Embedded videos (YouTube)
    - Callout/alert boxes (Note, Warning, Caution, Success)
  - Right sidebar: Table of contents from headings
- **Footer elements:**
  - "Was this helpful?" feedback widget
  - Related posts section
  - Share buttons (Twitter/X, LinkedIn, link copy)
  - Previous/next post navigation

### Release Notes (`/release-notes`)

- **Page title:** "Release Notes"
- **Version listing:**
  - Reverse chronological list of Chrome versions
  - Each entry shows:
    - Chrome version number (e.g., "Chrome 125")
    - Release date
    - Brief summary of major changes
    - Link to full release notes
  - Grouped by stable/beta/canary channel (optional filter)
- **Individual release page:**
  - Full list of changes categorized by: New features, Deprecations, Removals, Bug fixes
  - Links to relevant documentation and specs
  - Affected API/feature callouts

### Getting Started Tutorial (`/docs/extensions/get-started`)

- **Left sidebar:** Extensions documentation sidebar with "Getting Started" expanded
- **Main content:**
  - Step-by-step tutorial format
  - Numbered steps or multi-page tutorial progression
  - Code snippets for manifest.json, background scripts, content scripts, popup HTML
  - "Try it yourself" callouts
  - Screenshots of expected results
  - Navigation between tutorial pages (Previous/Next)
- **Breadcrumb:** Home > Docs > Extensions > Getting Started

### Search Results Page (`/search`)

- **Search input:** Prominent search bar at top, pre-filled with query
- **Results count:** "X results for 'query'"
- **Filter options:**
  - Filter by section: All, Docs, Blog, API Reference, Release Notes
  - Filter by content type
- **Result items:**
  - Page title (linked)
  - URL/breadcrumb path
  - Text excerpt with highlighted matching terms
  - Section/category badge
- **Pagination:** Numbered pages or infinite scroll

---

## Layout Structure

### Documentation Pages (Standard Template)

```
+----------------------------------------------------------+
|  [Logo]  Docs  Blog  Release Notes    [Search] [Theme]   |  <- Top nav (sticky)
+----------------------------------------------------------+
|  Home > Docs > Extensions > API Reference                |  <- Breadcrumb
+----------+----------------------------+------------------+
|          |                            |                  |
| Left     |   Main Content Area        | Right Sidebar    |
| Sidebar  |                            | (Table of        |
| (Nav)    |   # Page Title             |  Contents)       |
|          |                            |                  |
| - Section|   Content with headings,   | - Heading 1      |
| - Section|   code blocks, images,     | - Heading 2      |
|   - Item |   tables, etc.             |   - Sub-heading  |
|   - Item |                            | - Heading 3      |
| - Section|                            |                  |
|          |                            |                  |
+----------+----------------------------+------------------+
|                    Footer                                |
+----------------------------------------------------------+
```

- **Left sidebar:** ~250px wide, sticky, scrollable independently, collapsible on mobile
- **Main content:** Flexible width, centered, max-width ~900px
- **Right sidebar (TOC):** ~200px wide, sticky, hidden on smaller screens
- **Breakpoints:**
  - Desktop: >= 1200px (three-column layout)
  - Tablet: 768px - 1199px (two-column, TOC hidden)
  - Mobile: < 768px (single column, sidebar in drawer)

### Blog/Landing Pages

- No left sidebar
- Full-width or constrained content area
- Optional right sidebar for TOC on blog posts

---

## Visual Design

### Color Palette

- **Primary blue:** #1a73e8 (Google Blue)
- **Primary dark:** #174ea6
- **Background (light mode):** #ffffff
- **Background (dark mode):** #202124
- **Surface (light mode):** #f8f9fa (cards, sidebar)
- **Surface (dark mode):** #292a2d
- **Text primary (light):** #202124
- **Text primary (dark):** #e8eaed
- **Text secondary (light):** #5f6368
- **Text secondary (dark):** #9aa0a6
- **Border (light):** #dadce0
- **Border (dark):** #3c4043
- **Code background (light):** #f1f3f4
- **Code background (dark):** #2d2e30
- **Success green:** #1e8e3e
- **Warning yellow:** #f9ab00
- **Error red:** #d93025
- **Info blue:** #1a73e8

### Typography

- **Font family:** Google Sans (headings), Roboto (body text), Roboto Mono (code)
- **Fallback stack:** system-ui, -apple-system, sans-serif
- **Heading sizes:**
  - h1: 2.5rem (40px), font-weight 400-500
  - h2: 2rem (32px), font-weight 400
  - h3: 1.5rem (24px), font-weight 500
  - h4: 1.25rem (20px), font-weight 500
- **Body text:** 1rem (16px), line-height 1.6-1.75
- **Code text:** 0.875rem (14px), Roboto Mono

### Component Styles

- **Cards:** White background, subtle border or shadow, 8px border-radius, hover elevation effect
- **Buttons:** Rounded (20-24px radius), primary filled blue, secondary outlined
- **Navigation links:** No underline, color change on hover, active state with bottom border or background
- **Sidebar items:** Indented hierarchy, expand/collapse arrows, active item with blue left border or background tint
- **Breadcrumbs:** Separated by "/" or ">", muted text color, last item non-linked
- **Tags/chips:** Rounded pill shape, light background, border, small text
- **Code blocks:** Rounded corners, dark or light background depending on theme, language label, copy button in top-right corner

### Iconography

- Material Design icons (outlined style)
- Section-specific icons for navigation cards
- Inline icons for external links, copy actions, expand/collapse

---

## Interactive Features

### Search

- **Trigger:** Click search icon or press "/" keyboard shortcut
- **Behavior:** Overlay or expanding search bar in top nav
- **Autocomplete:** Dropdown with suggested pages/queries as user types
- **Results:** Navigates to `/search?q=query` on submit
- **Filtering:** Results filterable by section on search results page

### Collapsible Sidebar Sections

- **Behavior:** Click section header to expand/collapse child items
- **Visual:** Rotate arrow icon (chevron) on expand/collapse
- **State:** Current section auto-expanded, others collapsed by default
- **Animation:** Smooth height transition

### Code Blocks

- **Syntax highlighting:** Language-aware (JavaScript, JSON, HTML, CSS, TypeScript, etc.)
- **Copy button:** Appears on hover or always visible in top-right corner
- **Copy feedback:** Button text changes to "Copied!" briefly after click
- **Line numbers:** Optional, shown for longer blocks
- **Language label:** Displayed in top-left or top-right of block
- **Max height:** Scrollable if exceeding certain height, or expandable

### Tabbed Content

- **Usage:** Show alternative code examples (e.g., Manifest V2 vs V3, different languages)
- **Behavior:** Horizontal tab bar, clicking tab switches visible content panel
- **Visual:** Active tab has bottom border highlight, inactive tabs muted

### Expandable Sections

- **Usage:** FAQ-style sections, detailed explanations, optional content
- **Behavior:** Click header to toggle content visibility
- **Visual:** Plus/minus icon or chevron, smooth expand/collapse animation

### Dark/Light Mode Toggle

- **Trigger:** Click toggle button in top nav
- **Behavior:** Switches entire site theme
- **Persistence:** Preference saved in localStorage
- **Default:** Respects system preference (prefers-color-scheme)
- **Animation:** Smooth color transitions

### Table of Contents (Right Sidebar)

- **Generation:** Auto-generated from h2/h3 headings on the page
- **Behavior:** Highlights current section based on scroll position
- **Scrolling:** Clicking a TOC item smooth-scrolls to the heading
- **Sticky:** Stays visible while scrolling main content

### Responsive Behavior

- **Desktop (>=1200px):** Full three-column layout
- **Tablet (768px-1199px):** Two columns, TOC hidden, sidebar collapsible
- **Mobile (<768px):** Single column, sidebar in slide-out drawer, hamburger menu
- **Touch:** Larger tap targets, swipe gestures for sidebar

---

## URL Structure

```
/                                    Homepage
/docs                                Documentation landing
/docs/extensions                     Extensions overview
/docs/extensions/get-started         Getting started guide
/docs/extensions/develop             Development guides
/docs/extensions/reference/api       API reference listing
/docs/extensions/reference/api/{api} Individual API page (e.g., /api/tabs)
/docs/devtools                       DevTools documentation
/docs/devtools/{topic}               DevTools topic page
/docs/webstore                       Web Store documentation
/docs/web-platform                   Web platform docs
/blog                                Blog listing
/blog/{slug}                         Individual blog post
/release-notes                       Release notes listing
/release-notes/{version}             Version-specific release notes
/search?q={query}                    Search results
```

---

## Content Formatting

### Markdown Features in Content

- Standard markdown: headings, paragraphs, bold, italic, links, lists, images
- Fenced code blocks with language specifier
- Tables with header rows
- Callout/admonition blocks:
  - `Note` (blue/info)
  - `Warning` (yellow/caution)
  - `Caution` (red/danger)
  - `Success` (green/tip)
  - `Key term` (definition highlight)
- Embedded interactive demos (optional)
- API signature blocks with parameter tables

### Metadata per Page

- Title
- Description (for SEO/cards)
- Last updated date
- Author(s) (for blog posts)
- Tags/categories
- Reading time (blog posts)
- Table of contents (auto-generated)
