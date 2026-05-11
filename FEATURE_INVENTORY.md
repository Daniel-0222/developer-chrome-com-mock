# Feature Inventory: developer.chrome.com Mock

This document catalogs all features to be implemented in the developer.chrome.com mock site, organized by priority level.

---

## P0 - Required Features

These features are essential for a functional mock. The site cannot be considered usable without them.

### F-001: Global Navigation Bar

- **Description:** Persistent top navigation bar present on all pages.
- **Requirements:**
  - Chrome for Developers logo (left-aligned) linking to homepage
  - Primary navigation links: Docs, Blog, Release Notes, Extensions
  - Docs link opens a dropdown with sub-sections (Web Platform, Extensions, DevTools, Chrome OS, Web Store)
  - Active page/section highlighted in nav
  - Sticky/fixed position on scroll
  - Responsive: collapses to hamburger menu on mobile (<768px)
- **Pages affected:** All pages
- **Data needs:** Navigation link labels and URLs

### F-002: Search Functionality with Results Page

- **Description:** Site-wide search allowing users to find documentation, blog posts, and API references.
- **Requirements:**
  - Search icon/bar in the top navigation
  - Pressing "/" focuses the search input (keyboard shortcut)
  - Submit navigates to `/search?q={query}`
  - Search results page displays matching content with:
    - Result title (linked)
    - URL path / breadcrumb
    - Text excerpt with highlighted query terms
    - Section badge (Docs, Blog, API Reference, etc.)
  - Results count displayed (e.g., "12 results for 'tabs API'")
  - Filter by section: All, Docs, Blog, API Reference, Release Notes
  - Pagination or load-more for results exceeding page limit
- **Pages affected:** All pages (search trigger), `/search` (results page)
- **Data needs:** Searchable index of all content (titles, descriptions, body text)

### F-003: Documentation Pages with Sidebar Navigation

- **Description:** Documentation content pages with a left sidebar for hierarchical navigation within a documentation section.
- **Requirements:**
  - Left sidebar (~250px) with hierarchical navigation tree
  - Sidebar sections correspond to documentation categories (e.g., Getting Started, Develop, Reference)
  - Nested items with indentation showing hierarchy
  - Active page highlighted with distinct style (blue left border or background)
  - Current section auto-expanded in sidebar
  - Sidebar is sticky and independently scrollable
  - Main content area renders documentation with proper heading hierarchy, paragraphs, lists, links, images
  - Breadcrumb navigation above content
  - Responsive: sidebar becomes slide-out drawer on mobile
- **Pages affected:** `/docs/*`, `/docs/extensions/*`, `/docs/devtools/*`, `/docs/webstore/*`
- **Data needs:** Navigation tree structure per documentation section, page content

### F-004: Blog Listing with Pagination and Filtering

- **Description:** Blog index page showing all posts in reverse chronological order with pagination and category filtering.
- **Requirements:**
  - Page title "Blog"
  - List of blog post cards/rows, each showing:
    - Post title (linked to `/blog/{slug}`)
    - Author name
    - Publication date (formatted, e.g., "May 10, 2026")
    - Short excerpt or description (1-2 sentences)
    - Tags displayed as chips
    - Optional thumbnail image
  - Reverse chronological ordering
  - Pagination: page numbers at bottom, 10-15 posts per page
  - Tag/category filter bar at top (horizontal scrollable):
    - All, Extensions, DevTools, Web Platform, Privacy Sandbox, CSS, JavaScript, Performance, Security
  - Clicking a filter shows only matching posts
  - URL updates with filter parameter (e.g., `/blog?tag=extensions`)
- **Pages affected:** `/blog`
- **Data needs:** Blog post metadata (title, slug, author, date, excerpt, tags, thumbnail)

### F-005: Individual Blog Post Rendering

- **Description:** Full blog post page rendering markdown content with rich formatting.
- **Requirements:**
  - Post header: title, author (name + avatar), publication date, reading time estimate, tags
  - Rendered markdown content supporting:
    - Headings (h2-h4)
    - Paragraphs with proper spacing
    - Bold, italic, inline code
    - Links (internal and external, external opens in new tab)
    - Ordered and unordered lists
    - Images with optional captions
    - Blockquotes
    - Tables
    - Horizontal rules
    - Fenced code blocks with syntax highlighting
    - Callout/admonition boxes (Note, Warning, Caution, Success)
  - Content area centered with max-width for readability (~700-800px)
  - Previous/next post navigation at bottom
- **Pages affected:** `/blog/{slug}`
- **Data needs:** Full blog post content in markdown, post metadata

### F-006: Extensions API Reference Pages

- **Description:** Listing page of all chrome.* APIs and individual API detail pages.
- **Requirements:**
  - **Listing page (`/docs/extensions/reference/api`):**
    - Page title "API Reference"
    - Alphabetical or categorized listing of all APIs
    - Each entry: API name (e.g., `chrome.tabs`), one-line description, link to detail page
    - Grouping by category optional (Browser, Extension Management, Content & UI, etc.)
  - **Individual API page (`/docs/extensions/reference/api/{name}`):**
    - API name as page title
    - Description text
    - "Permissions" section listing required permissions
    - "Manifest" section showing required manifest keys
    - "Types" section with type definitions, properties, descriptions
    - "Methods" section with:
      - Method signature
      - Parameter table (name, type, description, required/optional)
      - Return type
      - Description
      - Code example
    - "Events" section with event details
    - Availability badges (e.g., "Since Chrome 88", "MV3 only")
  - Left sidebar navigation consistent with extensions docs
  - Breadcrumbs updated appropriately
- **Pages affected:** `/docs/extensions/reference/api`, `/docs/extensions/reference/api/{name}`
- **Data needs:** API definitions (name, description, permissions, types, methods, events, version info)

### F-007: Release Notes Listing by Chrome Version

- **Description:** Page listing Chrome release notes organized by version number.
- **Requirements:**
  - Page title "Release Notes"
  - List of Chrome versions in reverse chronological order
  - Each entry shows:
    - Version number (e.g., "Chrome 125")
    - Release date
    - Brief summary (1-2 sentences) of major changes
    - Link to full release notes page
  - Individual release page (`/release-notes/{version}`) with:
    - Full list of changes
    - Categorized sections: New Features, Deprecations, Removals, Bug Fixes
    - Links to relevant documentation
  - Optional channel filter (Stable, Beta, Dev, Canary)
- **Pages affected:** `/release-notes`, `/release-notes/{version}`
- **Data needs:** Release notes per version (version number, date, changes, categories)

### F-008: Breadcrumb Navigation

- **Description:** Breadcrumb trail showing the user's current location in the site hierarchy.
- **Requirements:**
  - Displayed below the top nav bar and above page content
  - Shows hierarchical path: Home > Section > Subsection > Page
  - Each breadcrumb segment is a clickable link except the current page
  - Segments separated by ">" or "/" divider
  - Consistent styling: muted text color, smaller font size
  - Last item (current page) is non-linked and uses primary text color
- **Pages affected:** All pages except homepage
- **Data needs:** Page hierarchy/URL structure mapping

### F-009: Code Blocks with Syntax Highlighting

- **Description:** Styled code blocks with language-aware syntax highlighting.
- **Requirements:**
  - Fenced code blocks render with syntax highlighting
  - Supported languages: JavaScript, TypeScript, JSON, HTML, CSS, Python, Shell/Bash
  - Language label displayed (e.g., "javascript" badge in corner)
  - Distinct background color from body text
  - Monospace font (Roboto Mono or similar)
  - Proper handling of long lines (horizontal scroll, no wrapping by default)
  - Dark/light theme variants
  - Inline code styled distinctly (background highlight, monospace)
- **Pages affected:** All content pages with code
- **Data needs:** Code content with language annotations

### F-010: Responsive Layout

- **Description:** Site adapts to different screen sizes providing usable experience across devices.
- **Requirements:**
  - **Desktop (>=1200px):** Full three-column layout (sidebar, content, TOC)
  - **Tablet (768px-1199px):** Two-column layout (sidebar + content), TOC hidden
  - **Mobile (<768px):** Single-column layout, sidebar in slide-out drawer
  - Navigation collapses to hamburger menu on mobile
  - Images scale appropriately
  - Tables become horizontally scrollable on small screens
  - Code blocks remain scrollable
  - Touch-friendly tap targets (minimum 44x44px)
  - No horizontal overflow on any breakpoint
- **Pages affected:** All pages
- **Data needs:** None (CSS/layout concern)

### F-011: Dark/Light Mode Toggle

- **Description:** User-controllable theme toggle switching between dark and light color schemes.
- **Requirements:**
  - Toggle button in top navigation bar (sun/moon icon)
  - Clicking toggles between light and dark themes
  - All page elements update: backgrounds, text colors, borders, code blocks, cards, sidebar
  - Theme preference saved to localStorage
  - On first visit, respects OS/browser preference (`prefers-color-scheme`)
  - Smooth transition between themes (CSS transitions on color properties)
  - No flash of wrong theme on page load (apply theme before render)
- **Pages affected:** All pages
- **Data needs:** None (CSS/JS concern)

---

## P1 - Important Features

These features significantly enhance usability and completeness. They should be implemented after P0 features are stable.

### F-100: Table of Contents Sidebar on Doc Pages

- **Description:** Right-side sidebar showing an auto-generated table of contents from page headings.
- **Requirements:**
  - Auto-generated from h2 and h3 headings on the current page
  - Displayed as a sticky sidebar on the right (~200px)
  - "On this page" heading above the list
  - Clicking a TOC item smooth-scrolls to the corresponding heading
  - Active section highlighted based on scroll position (intersection observer)
  - Nested indentation for h3 items under h2
  - Hidden on tablet and mobile breakpoints
  - Updates if page content changes dynamically
- **Pages affected:** `/docs/*`, `/blog/{slug}`
- **Data needs:** Derived from page heading structure

### F-101: Collapsible Sidebar Sections

- **Description:** Documentation sidebar sections can be expanded and collapsed to manage navigation complexity.
- **Requirements:**
  - Each top-level section in sidebar has expand/collapse toggle
  - Chevron icon rotates to indicate state (right = collapsed, down = expanded)
  - Clicking section header toggles child visibility
  - Smooth height animation on expand/collapse
  - Current page's section auto-expanded on page load
  - Other sections default to collapsed
  - State optionally persisted in localStorage
- **Pages affected:** All documentation pages with sidebar
- **Data needs:** Sidebar navigation structure with nesting

### F-102: Tag/Category Filtering on Blog

- **Description:** Interactive filtering of blog posts by tag or category on the blog listing page.
- **Requirements:**
  - Horizontal tag bar at top of blog listing
  - Tags: All, Extensions, DevTools, Web Platform, Privacy Sandbox, CSS, JavaScript, Performance, Security
  - Clicking a tag filters the visible posts to only those matching
  - "All" shows all posts (default)
  - Active tag visually distinguished (filled background vs outlined)
  - URL updates to reflect filter (e.g., `?tag=extensions`)
  - Direct URL access works (navigating to `/blog?tag=css` shows filtered results)
  - Post count updates to reflect filtered total
  - Smooth transition when filter changes (optional)
- **Pages affected:** `/blog`
- **Data needs:** Tags associated with each blog post

### F-103: Copy Button on Code Blocks

- **Description:** A button on code blocks allowing users to copy the code to clipboard with one click.
- **Requirements:**
  - Copy icon button positioned in top-right corner of each code block
  - Visible on hover or always visible
  - Clicking copies the code content (without line numbers) to clipboard
  - Button text/icon changes to checkmark/"Copied!" for 2 seconds after successful copy
  - Uses Clipboard API (`navigator.clipboard.writeText`)
  - Works in both light and dark themes
  - Does not copy the language label or other decorative elements
- **Pages affected:** All pages with code blocks
- **Data needs:** None (JavaScript interaction)

### F-104: Tabbed Content Sections

- **Description:** Horizontal tab interface for showing alternative content views (e.g., different code versions, different approaches).
- **Requirements:**
  - Horizontal tab bar with labeled tabs
  - Clicking a tab switches the visible content panel below
  - Active tab has visual indicator (bottom border, background change)
  - Inactive tabs have muted styling
  - Only one panel visible at a time
  - No page reload on tab switch
  - Common use cases:
    - Manifest V2 vs Manifest V3 code examples
    - JavaScript vs TypeScript examples
    - Different OS instructions
  - Content within tabs supports all standard formatting (code blocks, text, lists)
  - Tab state optionally synced across similar tab groups on the same page
- **Pages affected:** Documentation pages with alternative content
- **Data needs:** Tab labels and corresponding content per tab group

### F-105: Expandable/Collapsible Content Blocks

- **Description:** Sections of content that can be expanded or collapsed, used for FAQ-style content, optional details, or long reference material.
- **Requirements:**
  - Clickable header/summary bar
  - Content area expands/collapses below header on click
  - Plus/minus icon or chevron indicating state
  - Smooth expand/collapse animation
  - Multiple expandable sections can be open simultaneously (accordion behavior optional)
  - Supports full markdown content within expanded area
  - Accessible: uses `<details>`/`<summary>` or ARIA attributes
  - Default state configurable (open or closed)
- **Pages affected:** Documentation pages, FAQ sections
- **Data needs:** Section header and collapsible content

### F-106: Related Content Suggestions

- **Description:** Section at the bottom of content pages suggesting related documentation or blog posts.
- **Requirements:**
  - "Related content" or "See also" section below main content
  - 3-4 related page suggestions
  - Each suggestion shows: title, short description, section/type badge
  - Links navigate to the related page
  - Suggestions based on tags, category, or manual curation
  - Card-based layout or simple link list
- **Pages affected:** `/docs/*`, `/blog/{slug}`
- **Data needs:** Related page associations (manual or tag-based)

### F-107: Version Selector for API Docs

- **Description:** Dropdown or selector allowing users to view API documentation for a specific Chrome version.
- **Requirements:**
  - Dropdown/select element near the top of API reference pages
  - Lists available Chrome versions (e.g., Chrome 125, Chrome 124, Chrome 123, ...)
  - Selecting a version shows the API as it existed in that version
  - Indicates which APIs/methods were added, modified, or deprecated in each version
  - Default to latest stable version
  - URL parameter to link to specific version (e.g., `?version=125`)
  - "Latest" option always available
- **Pages affected:** `/docs/extensions/reference/api/*`
- **Data needs:** API availability data per Chrome version

---

## P2 - Nice-to-Have Features

These features add polish and enhanced user experience. Implement after P0 and P1 features are complete.

### F-200: Search Autocomplete Suggestions

- **Description:** As the user types in the search bar, a dropdown shows suggested pages and queries.
- **Requirements:**
  - Dropdown appears below the search input as user types
  - Shows after 2+ characters typed
  - Displays up to 5-8 suggestions
  - Suggestions include:
    - Page title matches
    - Popular/recent queries (if tracked)
  - Each suggestion shows: page title, section badge, brief context
  - Clicking a suggestion navigates directly to that page
  - Keyboard navigation: up/down arrows to select, Enter to navigate
  - Dropdown dismisses on Escape, click outside, or blur
  - Debounced input (200-300ms) to avoid excessive lookups
- **Pages affected:** All pages (search bar component)
- **Data needs:** Searchable content index for quick lookup

### F-201: Keyboard Shortcuts

- **Description:** Keyboard shortcuts for common navigation and interaction tasks.
- **Requirements:**
  - `/` - Focus search bar
  - `Escape` - Close search/modal/dropdown
  - `t` - Toggle dark/light mode (when not in input)
  - `[` / `]` - Navigate to previous/next page in documentation sequence
  - Shortcut hint overlay (triggered by `?` key)
  - Shortcuts disabled when user is typing in an input/textarea
- **Pages affected:** All pages
- **Data needs:** None (JavaScript interaction)

### F-202: Reading Progress Indicator

- **Description:** A visual indicator showing how far the user has scrolled through the current page content.
- **Requirements:**
  - Thin horizontal progress bar at the very top of the page (below or integrated with nav)
  - Fills from left to right as user scrolls down
  - Color matches primary blue (#1a73e8)
  - 0% at top of content, 100% at bottom of content
  - Smooth animation following scroll position
  - Only visible on content-heavy pages (blog posts, documentation)
  - Does not interfere with sticky navigation
- **Pages affected:** `/docs/*`, `/blog/{slug}`
- **Data needs:** None (scroll position calculation)

### F-203: Share Buttons

- **Description:** Buttons allowing users to share the current page on social media or copy the link.
- **Requirements:**
  - Share button group on blog posts and key documentation pages
  - Options: Twitter/X, LinkedIn, Copy link
  - Twitter/X: Opens compose tweet with page title and URL
  - LinkedIn: Opens share dialog with page URL
  - Copy link: Copies current URL to clipboard with "Copied!" feedback
  - Positioned near page header or as floating sidebar
  - Icons only (with tooltips) or icons with labels
  - Uses share URLs (no tracking scripts)
- **Pages affected:** `/blog/{slug}`, optionally `/docs/*`
- **Data needs:** Page title and URL

### F-204: Feedback Widget

- **Description:** "Was this helpful?" widget allowing users to rate page usefulness.
- **Requirements:**
  - Displayed at the bottom of documentation and blog pages
  - Question: "Was this helpful?"
  - Two buttons: thumbs up (Yes) and thumbs down (No)
  - Clicking shows a brief "Thank you for your feedback!" confirmation
  - Optional: clicking thumbs down expands a text area for written feedback
  - Feedback stored locally (mock does not need real backend)
  - Unobtrusive design, does not distract from content
  - State persisted per page (don't re-ask on revisit)
- **Pages affected:** `/docs/*`, `/blog/{slug}`
- **Data needs:** None (UI interaction, local storage)

---

## Feature Dependency Map

```
F-011 (Theme Toggle)
  |
  +-- All visual features depend on theme system
  
F-001 (Nav Bar)
  +-- F-002 (Search) -- embedded in nav
  +-- F-011 (Theme Toggle) -- embedded in nav
  +-- F-200 (Autocomplete) -- extends search

F-003 (Doc Pages + Sidebar)
  +-- F-100 (TOC Sidebar) -- right sidebar addition
  +-- F-101 (Collapsible Sections) -- sidebar enhancement
  +-- F-008 (Breadcrumbs) -- navigation aid
  +-- F-009 (Code Blocks) -- content rendering
  |     +-- F-103 (Copy Button) -- code block enhancement
  +-- F-104 (Tabbed Content) -- content component
  +-- F-105 (Expandable Blocks) -- content component

F-004 (Blog Listing)
  +-- F-102 (Tag Filtering) -- listing enhancement

F-005 (Blog Post)
  +-- F-009 (Code Blocks) -- content rendering
  +-- F-100 (TOC Sidebar) -- right sidebar
  +-- F-106 (Related Content) -- post footer
  +-- F-203 (Share Buttons) -- post sharing
  +-- F-204 (Feedback Widget) -- post footer

F-006 (API Reference)
  +-- F-107 (Version Selector) -- API version control
  +-- F-009 (Code Blocks) -- code examples

F-010 (Responsive Layout)
  +-- Affects all features
```

---

## Implementation Notes

### Technology Recommendations

- **Framework:** HTML/CSS/JavaScript (vanilla) or lightweight framework (e.g., 11ty, Astro, Next.js)
- **Syntax highlighting:** Prism.js or highlight.js
- **Markdown rendering:** marked.js or markdown-it
- **Search:** Client-side search with lunr.js or Fuse.js (for mock purposes)
- **Icons:** Material Design Icons (via CDN or SVG sprites)
- **Fonts:** Google Fonts (Google Sans, Roboto, Roboto Mono)

### Data Structure

Mock data should be stored as JSON or Markdown files with frontmatter:

- `/data/navigation.json` - Sidebar navigation trees
- `/data/blog/` - Blog posts as markdown with frontmatter
- `/data/docs/` - Documentation pages as markdown with frontmatter
- `/data/api/` - API reference definitions as JSON
- `/data/release-notes/` - Release notes as markdown or JSON

### Testing Considerations

- All P0 features must work correctly before P1 work begins
- Responsive layout tested at 375px, 768px, 1024px, 1440px widths
- Dark and light mode verified for all components
- Keyboard navigation tested for accessibility
- Links verified to not produce 404 errors within the mock
