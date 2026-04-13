Act as a senior frontend engineer specialized in UI animation and interaction design.

I already have a completed full-stack project called **KanyaExplore** built using Flask, MySQL, HTML, CSS, and vanilla JavaScript. The project structure and backend are finished and working.

Your task is ONLY to enhance the existing UI by adding modern UI effects without breaking existing functionality.

Important constraints:

* DO NOT redesign the project from scratch
* DO NOT change backend logic
* DO NOT change routing
* DO NOT modify database structure
* Only improve frontend visuals and interactions
* Work with existing HTML templates
* Add effects incrementally

Project frontend structure:

* templates/ (Jinja HTML pages)
* static/css/style.css
* static/js/
* static/img/

Your task:

1. Suggest UI effects that can be safely layered on top of the existing UI
2. Show exactly where to add them (file names and sections)
3. Provide minimal code additions instead of rewrites
4. Prefer CSS animations over heavy JS
5. Keep performance optimized

UI effects to consider adding:

Safe Effects (priority):

* Scroll reveal animation (Intersection Observer)
* Button hover animations
* Card hover elevation
* Image zoom hover
* Smooth scrolling
* Sticky navbar blur effect
* Fade page transitions
* Loading skeletons
* Gradient animations
* Focus animations for forms

Medium complexity:

* Parallax hero section
* Scroll progress bar
* Animated underline navigation
* Expandable search box
* Toast notifications
* Booking success animation
* Filter animation transitions

Advanced but optional:

* 3D card tilt effect
* Magnetic buttons
* Cursor glow effect
* Animated background particles (lightweight only)
* SVG path animations

Output format:

For each effect provide:

Effect Name:
Where to add:
File:
Code to add:
Why it improves UX:
Performance impact:

Example format:

Effect: Scroll reveal
File: static/js/animati
