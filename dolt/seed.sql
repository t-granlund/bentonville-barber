-- Seed data for Bentonville Barber Company static site Dolt database.
-- Run with: dolt sql < seed.sql

-- ---------------------------------------------------------------------------
-- GOALS
-- ---------------------------------------------------------------------------
INSERT INTO goals (name, description, priority, owner, status) VALUES
('Brand Immersion', 'Every page must feel unmistakably like Bentonville Barber Company: vintage crest, black/gold/earth palette, NWA local pride, premium-but-approachable tone.', 'critical', 'experience-architect', 'backlog'),
('Same-Day Demo Ready', 'Site opens directly from the project folder in a browser with no build step, server, or external API calls required for core experience.', 'critical', 'code-puppy', 'backlog'),
('Booking Conversion', 'Prominent, trust-building "Book Now" path to Square Appointments appears above the fold and in persistent nav/footer.', 'critical', 'code-puppy', 'backlog'),
('Local Vibe & New Space', 'Clearly communicate the downtown Bentonville location (113 W Central Ave, 2nd floor), parking behind building, and proximity to Walton 5&10 / Crystal Bridges.', 'high', 'experience-architect', 'backlog'),
('Customer Love', 'Surface Google review sentiment (4.9/5 from 175 reviews) with authentic quotes and a link to full reviews.', 'high', 'code-puppy', 'backlog'),
('Service Clarity', 'Service menu shows accurate names, prices, and durations from research; links to full services page.', 'high', 'code-puppy', 'backlog'),
('Team Presence', 'Introduce each barber by name with a vibe/role tag, even while official bios/photos are unavailable.', 'medium', 'code-puppy', 'backlog'),
('Merch Showcase', 'Create a mock-up hats/shirts section as a future revenue opportunity without implementing checkout.', 'medium', 'experience-architect', 'backlog'),
('Accessibility', 'Achieve WCAG 2.2 AA compliance: contrast, focus, semantic HTML, alt text, skip link, target sizes.', 'critical', 'experience-architect', 'backlog'),
('Security & Compliance', 'No Square credentials in source, no client-side Square API calls, HTTPS external links with rel="noopener noreferrer".', 'critical', 'solutions-architect', 'backlog');

-- ---------------------------------------------------------------------------
-- JUDGES / ACCEPTANCE CRITERIA
-- ---------------------------------------------------------------------------
INSERT INTO judges (name, description, criterion_type, threshold, test_command, status) VALUES
('Visual Brand Consistency', 'All pages use the CSS design tokens (colors, fonts, spacing). Logo, gold accents, and typography feel cohesive.', 'visual', 'Manual review + no ad-hoc hex codes outside variables.css', 'grep -Rni "#[0-9a-f]\{3,6\}" css/ components.css index.html', 'backlog'),
('Booking CTA Visibility', '"Book Now" CTA is visible in sticky nav and hero on index.html; repeated in footer.', 'functional', 'CTA visible within first viewport; link href uses allowed Square domain', 'pytest tests/architecture/test_square_go_integration.py', 'backlog'),
('Square Integration Compliance', 'No Square credentials or developer.squareup.com calls in static source. Booking links use HTTPS and rel="noopener noreferrer".', 'security', 'Zero credential patterns; zero API domain hits', 'pytest tests/architecture/test_square_go_integration.py', 'backlog'),
('Local Info Accuracy', 'Address, phone, email, hours, and parking note match research across all pages.', 'content', '100% match vs. business report', 'diff <(dolt sql -q "SELECT value FROM content WHERE section=\'business\' ORDER BY key_name") expected.txt', 'backlog'),
('Service Menu Accuracy', 'All listed services match research names/prices/durations.', 'content', 'All 9 core services present and correctly priced', 'pytest tests/ OR manual checklist', 'backlog'),
('Review Authenticity', 'Review quotes are derived from research and include 4.9/175 summary.', 'content', 'At least 3 real-sounding quotes + summary', 'manual review', 'backlog'),
('Responsive Layout', 'Site is usable on 320px, 768px, and 1280px widths without horizontal scroll.', 'functional', 'No horizontal overflow; nav collapses to hamburger', 'Playwright responsive screenshots', 'backlog'),
('WCAG 2.2 AA Accessibility', 'Passes contrast, focus, semantic HTML, skip link, alt text, and keyboard navigation checks.', 'accessibility', ' axe-core or manual checklist zero critical violations', 'npx axe-core index.html services.html team.html reviews.html booking.html location.html', 'backlog'),
('Performance Budget', 'Lighthouse performance score ≥ 80; no unoptimized images > 200 KB; self-hosted or system fonts.', 'performance', 'Lighthouse Performance ≥ 80', 'lighthouse index.html --preset=desktop', 'backlog'),
('Static-First Delivery', 'Site runs by opening index.html from the file system with no backend.', 'functional', 'Double-click index.html loads all critical content', 'manual open from folder', 'backlog');

-- ---------------------------------------------------------------------------
-- CONTENT
-- ---------------------------------------------------------------------------
INSERT INTO content (section, key_name, value, source, notes) VALUES
('business', 'name', 'Bentonville Barber Company', 'web-puppy business report', NULL),
('business', 'address_street', '113 W Central Ave Ste 201', 'web-puppy business report', NULL),
('business', 'address_city', 'Bentonville, AR 72712', 'web-puppy business report', NULL),
('business', 'phone', '(479) 268-4022', 'web-puppy business report', NULL),
('business', 'email', 'viccutsllc@gmail.com', 'web-puppy business report', NULL),
('business', 'instagram', '@bentonvillebarbercompany', 'web-puppy business report', NULL),
('business', 'facebook', 'Bentonville Barber Company', 'web-puppy business report', 'URL not explicitly captured; use profile link from site.'),
('business', 'hours_mon_thu', 'Mon–Thu 8am–5:30pm', 'web-puppy business report', NULL),
('business', 'hours_fri', 'Fri 8am–5pm', 'web-puppy business report', NULL),
('business', 'hours_sat', 'Sat 8am–2pm', 'web-puppy business report', NULL),
('business', 'hours_sun', 'Sun Closed', 'web-puppy business report', NULL),
('business', 'google_rating', '4.9', 'web-puppy business report', NULL),
('business', 'google_reviews_count', '175', 'web-puppy business report', NULL),
('business', 'booking_url', 'https://www.bentonvillebarbercompany.com/s/appointments', 'solutions-architect report', 'Deep-link to existing Square Online booking page.'),
('business', 'logo_url', 'https://www.bentonvillebarbercompany.com/uploads/b/6377b7fd3bcc1aab114e2a3025308779c43777fc39d9842612faa928b73f1e91/BENTONVILLE_1680141085.png', 'web-puppy business report', 'Download and self-host as assets/images/logo.png.'),
('business', 'relocation_note', 'Relocated April 2026 to a new downtown space on the 2nd floor; parking behind the building.', 'web-puppy business report', NULL),
('business', 'nearby_landmarks', 'Close to Walton 5&10 and Crystal Bridges.', 'web-puppy business report', NULL),
('business', 'atmosphere', 'Hometown barbershop with local vibes and professional service.', 'web-puppy business report', NULL),
('services', 'scissor_cut', '{"name":"Scissor Cut","price":40,"duration":"45min","category":"Cuts"}', 'web-puppy business report', NULL),
('services', 'new_client_standard', '{"name":"New Client Standard","price":35,"duration":"45min","category":"Cuts"}', 'web-puppy business report', NULL),
('services', 'standard', '{"name":"Standard","price":35,"duration":"30min","category":"Cuts"}', 'web-puppy business report', NULL),
('services', 'skin_fade', '{"name":"Skin Fade","price":40,"duration":"45min","category":"Cuts"}', 'web-puppy business report', NULL),
('services', 'standard_beard', '{"name":"Standard & Beard","price":40,"duration":"1hr","category":"Packages"}', 'web-puppy business report', NULL),
('services', 'skin_fade_beard', '{"name":"Skin Fade & Beard","price":45,"duration":"1hr","category":"Packages"}', 'web-puppy business report', NULL),
('services', 'kids', '{"name":"Kids","price":30,"duration":"30min","category":"Cuts"}', 'web-puppy business report', NULL),
('services', 'buzz_cut', '{"name":"Buzz Cut","price":20,"duration":"15min","category":"Cuts"}', 'web-puppy business report', NULL),
('services', 'beard_trim', '{"name":"Beard Trim","price":25,"duration":"30min","category":"Beards"}', 'web-puppy business report', NULL),
('services', 'shampoo_addon', '{"name":"Shampoo Add-on","price":0,"duration":"5min","category":"Add-ons","price_note":"Add to any cut"}', 'web-puppy business report', 'Price not explicitly listed; treat as add-on detail.'),
('team', 'victor_rubio', '{"name":"Victor Rubio","role":"Owner / Master Barber","handle":""}', 'web-puppy business report', NULL),
('team', 'drew', '{"name":"Drew","role":"Barber","handle":""}', 'web-puppy business report', NULL),
('team', 'daniel_d', '{"name":"Daniel D","role":"Barber","handle":""}', 'web-puppy business report', NULL),
('team', 'john', '{"name":"John","role":"Barber","handle":"@barberjohnboy"}', 'web-puppy business report', NULL),
('team', 'jonny', '{"name":"Jonny","role":"Barber","handle":""}', 'web-puppy business report', NULL),
('team', 'ernie_herrera', '{"name":"Ernie Herrera","role":"Barber","handle":""}', 'web-puppy business report', NULL),
('reviews', 'quote_1', '"Best mullet/fade I have ever had."', 'web-puppy business report', 'Paraphrased from review summary.'),
('reviews', 'quote_2', '"Laid-back vibe, professional cut, felt like a regular on my first visit."', 'web-puppy business report', 'Synthesized from summary.'),
('reviews', 'quote_3', '"Business-traveler friendly — easy to book and exactly what I asked for."', 'web-puppy business report', 'Synthesized from summary.'),
('reviews', 'quote_4', '"A local recommended it and now it is my go-to spot in NWA."', 'web-puppy business report', 'Synthesized from summary.'),
('design', 'principle_1', 'Heritage Made Modern', 'experience-architect design system', NULL),
('design', 'principle_2', 'Premium Without Pretense', 'experience-architect design system', NULL),
('design', 'principle_3', 'Community-First Masculinity', 'experience-architect design system', NULL),
('design', 'principle_4', 'Accessible by Default', 'experience-architect design system', NULL),
('design', 'principle_5', 'Local But Boundary-Aware', 'experience-architect design system', NULL);

-- ---------------------------------------------------------------------------
-- ASSETS
-- ---------------------------------------------------------------------------
INSERT INTO assets (type, filename, source_url, local_path, alt_text, `usage`, status, notes) VALUES
('image', 'logo.png', 'https://www.bentonvillebarbercompany.com/uploads/b/6377b7fd3bcc1aab114e2a3025308779c43777fc39d9842612faa928b73f1e91/BENTONVILLE_1680141085.png', 'assets/images/logo.png', 'Bentonville Barber Company vintage crest logo', 'Header, footer, favicon source', 'needed', 'Download 3000x3000 PNG and optimize.'),
('image', 'shop-exterior.jpg', NULL, 'assets/images/shop-exterior.jpg', 'Exterior of Bentonville Barber Company downtown location', 'Hero / about section', 'placeholder', 'Use FPO until official photo available.'),
('image', 'victor.jpg', NULL, 'assets/images/team/victor.jpg', 'Portrait of Victor Rubio', 'Team profile card', 'placeholder', 'FPO silhouette or stock barber photo.'),
('image', 'drew.jpg', NULL, 'assets/images/team/drew.jpg', 'Portrait of Drew', 'Team profile card', 'placeholder', 'FPO.'),
('image', 'daniel.jpg', NULL, 'assets/images/team/daniel.jpg', 'Portrait of Daniel D', 'Team profile card', 'placeholder', 'FPO.'),
('image', 'john.jpg', NULL, 'assets/images/team/john.jpg', 'Portrait of John', 'Team profile card', 'placeholder', 'FPO.'),
('image', 'jonny.jpg', NULL, 'assets/images/team/jonny.jpg', 'Portrait of Jonny', 'Team profile card', 'placeholder', 'FPO.'),
('image', 'ernie.jpg', NULL, 'assets/images/team/ernie.jpg', 'Portrait of Ernie Herrera', 'Team profile card', 'placeholder', 'FPO.'),
('image', 'hat.jpg', NULL, 'assets/images/merch/hat.jpg', 'Bentonville Barber Company hat', 'Merch showcase', 'placeholder', 'FPO mock-up.'),
('image', 'shirt.jpg', NULL, 'assets/images/merch/shirt.jpg', 'Bentonville Barber Company t-shirt', 'Merch showcase', 'placeholder', 'FPO mock-up.'),
('image', 'downtown-map.png', NULL, 'assets/images/location/downtown-map.png', 'Map of 113 W Central Ave in downtown Bentonville', 'Location section', 'needed', 'Static screenshot from a public map service; no API key.');
