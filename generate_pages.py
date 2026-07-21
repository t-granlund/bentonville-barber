#!/usr/bin/env python3
"""Generate static HTML pages for the Bentonville Barber Company mock-up."""
from pathlib import Path

BOOKING_URL = "https://www.bentonvillebarbercompany.com/s/appointments"
DIRECTIONS_URL = "https://www.google.com/maps/dir/?api=1&destination=113+W+Central+Ave+Ste+201+Bentonville+AR+72712"
SITE_URL = "https://www.bentonvillebarbercompany.com"

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&amp;family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0&amp;display=swap" rel="stylesheet">"""

CSS = """<link rel="stylesheet" href="css/variables.css">
  <link rel="stylesheet" href="css/base.css">
  <link rel="stylesheet" href="css/components.css">
  <link rel="stylesheet" href="css/pages.css">"""

FAVICON = """<link rel="icon" type="image/png" sizes="32x32" href="assets/images/favicon-32.png">
  <link rel="apple-touch-icon" href="assets/images/favicon.png">"""

# Material Symbols icons for booking options
ICON_CALENDAR = '<span class="material-symbols-outlined" aria-hidden="true">calendar_today</span>'
ICON_PHONE = '<span class="material-symbols-outlined" aria-hidden="true">phone</span>'
ICON_DOOR = '<span class="material-symbols-outlined" aria-hidden="true">door_open</span>'
ICON_PARKING = '<span class="material-symbols-outlined" aria-hidden="true">local_parking</span>'
ICON_STAR = '<span class="material-symbols-outlined m3-rating__star" aria-hidden="true">star</span>'

# JSON-LD structured data for local business SEO
JSONLD_BUSINESS = """<script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "HairSalon",
    "name": "Bentonville Barber Company",
    "image": "assets/images/logo.png",
    "@id": "https://www.bentonvillebarbercompany.com",
    "url": "https://www.bentonvillebarbercompany.com",
    "telephone": "+14792684022",
    "email": "viccutsllc@gmail.com",
    "priceRange": "$$",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "113 W Central Ave, Suite 201",
      "addressLocality": "Bentonville",
      "addressRegion": "AR",
      "postalCode": "72712",
      "addressCountry": "US"
    },
    "geo": {
      "@type": "GeoCoordinates",
      "latitude": 36.3721817,
      "longitude": -94.2094634
    },
    "openingHoursSpecification": [
      {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday"], "opens": "08:00", "closes": "17:30"},
      {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "08:00", "closes": "17:00"},
      {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "14:00"}
    ],
    "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.9", "reviewCount": "175"}
  }
  </script>"""


def header(active_page):
    nav_items = [
        ("Services", "services.html"),
        ("Team", "team.html"),
        ("Gallery", "gallery.html"),
        ("Reviews", "reviews.html"),
        ("Merch", "merch.html"),
        ("Location", "location.html"),
    ]
    links = []
    for label, href in nav_items:
        current = ' aria-current="page"' if href == active_page else ""
        links.append(f'<li><a class="m3-nav__link" href="{href}"{current}>{label}</a></li>')
    return f"""<header class="m3-app-bar">
    <div class="container m3-app-bar__container">
      <a class="m3-logo" href="index.html" aria-label="Bentonville Barber Company home">
        <img class="m3-logo__img" src="assets/images/logo.png" alt="Bentonville Barber Company vintage crest logo">
        <span class="m3-logo__wordmark">Bentonville<span>Barber Company</span></span>
      </a>
      <button class="m3-icon-button m3-theme-toggle js-theme-toggle" aria-label="Switch to dark mode">
        <span class="material-symbols-outlined" aria-hidden="true">dark_mode</span>
      </button>
      <button class="m3-icon-button m3-nav-toggle js-nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="nav-menu">
        <span class="material-symbols-outlined" aria-hidden="true">menu</span>
      </button>
      <nav id="nav-menu" class="m3-nav m3-nav-menu js-nav-menu" aria-label="Primary">
        <ul class="m3-nav__list">
          {''.join(links)}
          <li class="m3-nav__cta"><a class="m3-button m3-button--filled" href="{BOOKING_URL}" target="_blank" rel="noopener noreferrer">Book Now</a></li>
        </ul>
      </nav>
    </div>
  </header>"""


def footer():
    return f"""<footer class="footer">
    <div class="container">
      <div class="footer__grid">
        <div class="footer__brand">
          <a class="m3-logo" href="index.html" aria-label="Bentonville Barber Company home">
            <img class="m3-logo__img" src="assets/images/logo.png" alt="">
            <span class="m3-logo__wordmark">Bentonville<span>Barber Company</span></span>
          </a>
          <p>Hometown barbering on Central Avenue. Local vibes, professional service.</p>
        </div>
        <div>
          <p class="footer__title">Explore</p>
          <ul class="footer__list">
            <li><a href="services.html">Services</a></li>
            <li><a href="team.html">Team</a></li>
            <li><a href="gallery.html">Gallery</a></li>
            <li><a href="reviews.html">Reviews</a></li>
            <li><a href="merch.html">Merch</a></li>
            <li><a href="location.html">Location</a></li>
            <li><a href="booking.html">Book</a></li>
          </ul>
        </div>
        <div>
          <p class="footer__title">Hours</p>
          <ul class="footer__list">
            <li>Mon-Thu: 8am-5:30pm</li>
            <li>Fri: 8am-5pm</li>
            <li>Sat: 8am-2pm</li>
            <li>Sun: Closed</li>
          </ul>
        </div>
        <div>
          <p class="footer__title">Contact</p>
          <ul class="footer__list">
            <li><a href="tel:+14792684022">(479) 268-4022</a></li>
            <li><a href="mailto:viccutsllc@gmail.com">viccutsllc@gmail.com</a></li>
            <li><a href="https://www.instagram.com/bentonvillebarbercompany" target="_blank" rel="noopener noreferrer">Instagram</a></li>
            <li><a href="https://www.facebook.com/profile.php?id=100091436125853" target="_blank" rel="noopener noreferrer">Facebook</a></li>
          </ul>
        </div>
      </div>
      <div class="footer__bottom">
        <p>&copy; <span class="js-year">2026</span> Bentonville Barber Company. Mock-up only.</p>
        <p><a href="privacy.html">Privacy</a> &middot; <a href="booking.html">Book</a></p>
      </div>
    </div>
  </footer>
  <script src="js/main.js"></script>
  <script src="js/theme-toggle.js"></script>"""


def shell(active, title, description, main_content):
    og_image = f"{SITE_URL}/assets/images/photos/hero-bg.jpg"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITE_URL}/{active}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:site_name" content="Bentonville Barber Company">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{og_image}">
  <link rel="canonical" href="{SITE_URL}/{active}">
  {FAVICON}
  {FONTS}
  {CSS}
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {header(active)}
  <main id="main-content">
    {main_content}
  </main>
  {footer()}
  {JSONLD_BUSINESS}
</body>
</html>"""


def _stars():
    return f'<div class="m3-rating" role="img" aria-label="5 out of 5 stars">{ICON_STAR * 5}</div>'


def services_page():
    services = [
        ("Cuts", [
            ("Scissor Cut", "$40", "45 min", "Clipper-free shape-up finished with a hot-lather neck clean-up."),
            ("Standard", "$35", "30 min", "Clean, efficient cut for your regular maintenance."),
            ("New Client Standard", "$35", "45 min", "A little extra time for first-timers to get the shape just right."),
            ("Skin Fade", "$40", "45 min", "Tight taper blended down to the skin for a crisp finish."),
            ("Buzz Cut", "$20", "15 min", "Single length from top to bottom, no-nonsense and sharp."),
            ("Kids Cut", "$30", "30 min", "Patient, friendly service for younger clients."),
        ]),
        ("Packages", [
            ("Standard & Beard", "$40", "1 hr", "Full haircut plus beard shape and hot-lather neck finish."),
            ("Skin Fade & Beard", "$45", "1 hr", "Skin fade with a full beard detail and finish."),
        ]),
        ("Beards & Add-ons", [
            ("Beard Trim", "$25", "30 min", "Shape, line-up, and clean-up for your beard."),
            ("Shampoo Add-on", "Add on", "5 min", "Refresh the scalp before or after your cut."),
        ]),
    ]
    cards = []
    for category, items in services:
        cards.append(f'<div class="service-category"><h2 class="service-category__title">{category}</h2><div class="card-grid">')
        for name, price, duration, desc in items:
            cards.append(f"""<article class="m3-card m3-card--outlined">
            <div class="m3-card__content">
              <div class="m3-card__actions" style="padding-top:0">
                <span class="m3-chip m3-chip--assist"><span class="m3-chip__icon material-symbols-outlined" aria-hidden="true">schedule</span>{duration}</span>
                <span class="m3-card__price">{price}</span>
              </div>
              <h3 class="m3-card__headline">{name}</h3>
              <p class="m3-card__supporting-text">{desc}</p>
              <div class="m3-card__actions">
                <a class="m3-button m3-button--text" href="{BOOKING_URL}" target="_blank" rel="noopener noreferrer">Book now</a>
              </div>
            </div>
          </article>""")
        cards.append("</div></div>")
    return shell(
        "services.html",
        "Services | Bentonville Barber Company",
        "Full service menu for Bentonville Barber Company: cuts, fades, beard trims, and kids cuts on Central Avenue.",
        f"""<section class="services-hero text-center" aria-labelledby="services-hero-title">
      <div class="container">
        <h1 id="services-hero-title">The Full Menu</h1>
        <p class="lead">Straightforward pricing, real time blocks, no surprises.</p>
      </div>
    </section>
    <section class="section section--surface" aria-label="Service experience">
      <div class="container">
        <div class="split-section">
          <div class="split-section__media">
            <img src="assets/images/photos/services-cape.jpg" alt="Barber chair with a patterned sunburst cape in the Bentonville shop" loading="lazy" decoding="async">
          </div>
          <div>
            <span class="section__eyebrow" style="color:var(--md-sys-color-primary)">The Chair</span>
            <h2>Every cut gets its time.</h2>
            <p class="lead">No rushed clips here. We block real time for every service so your barber can focus on the details — a clean fade, a sharp line-up, or a classic scissor cut finished with a hot-lather neck.</p>
            <p>Not sure what to book? Start with a Standard or New Client Standard and your barber will tailor the cut from there.</p>
            <a class="m3-button m3-button--outlined" href="{BOOKING_URL}" target="_blank" rel="noopener noreferrer">Book Now</a>
          </div>
        </div>
      </div>
    </section>
    <section class="section" aria-label="Service menu">
      <div class="container">
        {''.join(cards)}
        <p class="text-center" style="margin-top:var(--space-2xl)"><a class="m3-button m3-button--filled" href="{BOOKING_URL}" target="_blank" rel="noopener noreferrer">Book an Appointment</a></p>
      </div>
    </section>""",
    )


def team_page():
    members = [
        ("victor", "Victor Rubio", "Owner / Master Barber", "The shop’s founder. Calm, precise, and serious about every detail — seen here finishing a cut by the window."),
        ("drew", "Drew", "Barber", "Fade and blend specialist. Look for the white tee, geometric sunburst cape, and steady clipper work against the brick wall."),
        ("daniel", "Daniel D", "Barber", "Texture, mullets, and laid-back conversation. Usually found behind the striped cape with glasses and a focused eye."),
        ("john", "John", "Barber", "Precision taper and scissor work. Rolled sleeves, cap, and tattooed forearms — and yes, he’s on Instagram at @barberjohnboy."),
        ("jonny", "Jonny", "Barber", "Classic cuts and sharp beard detailing. Easy to spot in the white tee and ball cap, cape stripes and all."),
        ("ernie", "Ernie Herrera", "Barber", "New to the chair, driven, and ready to earn your repeat business."),
    ]
    cards = []
    for slug, name, role, bio in members:
        cards.append(f"""<article class="team-card">
          <img class="team-card__img" src="assets/images/team/{slug}.jpg" alt="{name} at work in the barbershop" loading="lazy" decoding="async">
          <div class="team-card__content">
            <span class="team-card__role">{role}</span>
            <h3>{name}</h3>
            <p>{bio}</p>
            <a class="m3-button m3-button--tonal" href="{BOOKING_URL}" target="_blank" rel="noopener noreferrer" style="font-size:0.75rem">Book with {name.split()[0]}</a>
          </div>
        </article>""")
    return shell(
        "team.html",
        "Team | Bentonville Barber Company",
        "Meet the barbers of Bentonville Barber Company on Central Avenue.",
        f"""<section class="team-hero text-center" aria-labelledby="team-hero-title">
      <div class="container">
        <h1 id="team-hero-title">Meet the Chair</h1>
        <p class="lead">Six barbers, one downtown shop. Each brings their own specialty and energy.</p>
      </div>
    </section>
    <section class="section section--surface" aria-label="Barber profiles">
      <div class="container">
        <h2 class="section__title text-center">Current Roster</h2>
        <div class="team-grid">
          {''.join(cards)}
        </div>
      </div>
    </section>""",
    )


def reviews_page():
    reviews = [
        ("Came in for a mullet and Daniel delivered! Great vibe at this shop - laid back and high quality. Best mullets in NWA. Highly recommend.", "Kevin K."),
        ("Great service and great guys here! Highly recommend them to anyone looking for a quality local barbershop!", "Brittney M."),
        ("Booked in during a business trip, great haircut and friendly barbers. Recommend.", "Scott L."),
        ("Stu has been my barber for the entire year and I've never been disappointed leaving from the shop. Highly recommend.", "Allan"),
        ("A local recommended it and now it is my go-to spot in NWA.", "Neighborhood regular"),
    ]
    cards = []
    for quote, author in reviews:
        cards.append(f"""<blockquote class="review-card">
          {_stars()}
          <p class="review-card__text">\"{quote}\"</p>
          <footer class="review-card__author">- {author}</footer>
        </blockquote>""")
    return shell(
        "reviews.html",
        "Reviews | Bentonville Barber Company",
        "See what neighbors are saying about Bentonville Barber Company in downtown Bentonville, AR.",
        f"""<section class="reviews-hero text-center" aria-labelledby="reviews-hero-title">
      <div class="container">
        <h1 id="reviews-hero-title">What Neighbors Say</h1>
        <p class="lead"><strong>4.9 out of 5</strong> from <strong>175 Google reviews</strong>. Thanks for keeping us busy, Bentonville.</p>
      </div>
    </section>
    <section class="section reviews-section" aria-label="Customer reviews">
      <div class="reviews-section__bg">
        <img src="assets/images/photos/reviews-wall.jpg" alt="" aria-hidden="true" loading="lazy" decoding="async">
      </div>
      <div class="container">
        <div class="reviews-grid">
          {''.join(cards)}
        </div>
        <p class="text-center" style="margin-top:var(--space-2xl)"><a class="m3-button m3-button--tonal" href="https://www.google.com/search?q=Bentonville+Barber+Company+reviews" target="_blank" rel="noopener noreferrer">Read on Google</a></p>
      </div>
    </section>""",
    )


def merch_page():
    items = [
        ("hat", "Dad Hat", "$28", "Black unstructured hat with gold crest embroidery."),
        ("shirt", "Vintage Crest Tee", "$32", "Heavy cotton tee in cream with the shop crest on the chest."),
        ("trail-cap", "Trail Cap", "$26", "Low-profile cap for downtown rides and square strolls."),
        ("long-sleeve", "Long Sleeve Barbershop Tee", "$38", "Soft long sleeve with small chest logo and back detail."),
    ]
    cards = []
    for img, name, price, desc in items:
        cards.append(f"""<article class="m3-card m3-card--elevated merch-card">
          <img class="merch-card__img" src="assets/images/merch/{img}.svg" alt="Mock-up of {name}" loading="lazy" decoding="async">
          <div class="m3-card__content">
            <h3 class="m3-card__headline">{name}</h3>
            <p class="m3-card__price">{price}</p>
            <p class="m3-card__supporting-text">{desc}</p>
            <div class="m3-card__actions">
              <button class="m3-button m3-button--outlined" type="button" disabled>Ask at the shop</button>
            </div>
          </div>
        </article>""")
    return shell(
        "merch.html",
        "Merch | Bentonville Barber Company",
        "Shop Bentonville Barber Company hats, shirts, and gear on Central Avenue.",
        f"""<section class="merch-hero text-center" aria-labelledby="merch-hero-title">
      <div class="container">
        <h1 id="merch-hero-title">Shop the Brand</h1>
        <p class="lead">Hats, tees, and gear for the neighborhood. Ask your barber what's in stock.</p>
      </div>
    </section>
    <section class="section section--surface" aria-label="Merchandise showcase">
      <div class="container">
        <h2 class="section__title text-center">Available Now</h2>
        <div class="merch-grid">
          {''.join(cards)}
        </div>
        <p class="text-center" style="margin-top:var(--space-2xl)">Want something you don't see? Drop us a note or ask during your next cut.</p>
      </div>
    </section>""",
    )


def booking_page():
    return shell(
        "booking.html",
        "Book Now | Bentonville Barber Company",
        "Book your appointment at Bentonville Barber Company through Square Appointments.",
        f"""<section class="booking-hero" aria-labelledby="booking-hero-title">
      <div class="container">
        <h1 id="booking-hero-title">Book Your Chair</h1>
        <p class="lead">Reserve online through our secure Square Appointments page, or give us a call.</p>
      </div>
    </section>
    <section class="section" aria-label="Booking options">
      <div class="container">
        <h2 class="section__title text-center">Choose How to Book</h2>
        <div class="booking-options">
          <div class="booking-option">
            <div class="booking-option__icon" aria-hidden="true">{ICON_CALENDAR}</div>
            <h3>Book Online</h3>
            <p>Pick your service, barber, and time through Square. Fast, secure, and mobile-friendly.</p>
            <a class="m3-button m3-button--filled" href="{BOOKING_URL}" target="_blank" rel="noopener noreferrer">Book Online</a>
          </div>
          <div class="booking-option">
            <div class="booking-option__icon" aria-hidden="true">{ICON_PHONE}</div>
            <h3>Call or Text</h3>
            <p>Have a question or need a same-day spot? Reach the shop directly.</p>
            <a class="m3-button m3-button--outlined" href="tel:+14792684022">(479) 268-4022</a>
          </div>
          <div class="booking-option">
            <div class="booking-option__icon" aria-hidden="true">{ICON_DOOR}</div>
            <h3>Walk In</h3>
            <p>We welcome walk-ins when chairs are open. Check current wait times by calling ahead.</p>
            <a class="m3-button m3-button--outlined" href="location.html">Find Us</a>
          </div>
        </div>
        <div class="text-center" style="margin-top:var(--space-2xl)">
          <p>Powered by Square Appointments. Secure checkout by Square.</p>
        </div>
      </div>
    </section>""",
    )


def location_page():
    return shell(
        "location.html",
        "Location | Bentonville Barber Company",
        "Find Bentonville Barber Company at 113 W Central Ave Suite 201 in downtown Bentonville, AR.",
        f"""<section class="location-hero text-center" aria-labelledby="location-hero-title">
      <div class="container">
        <h1 id="location-hero-title">Find Us Downtown</h1>
        <p class="lead">113 W Central Ave, Suite 201 - on the Bentonville square corridor.</p>
      </div>
    </section>
    <section class="section section--surface" aria-label="Location and hours">
      <div class="container">
        <div class="split-section">
          <div class="split-section__media">
            <img src="assets/images/photos/location-interior.jpg" alt="Interior of Bentonville Barber Company with barber chairs and brick walls" loading="lazy" decoding="async">
          </div>
          <div>
            <h2>Hours</h2>
            <table class="hours-table">
              <thead><tr><th>Day</th><th>Hours</th></tr></thead>
              <tbody>
                <tr><td>Mon-Thu</td><td>8:00am - 5:30pm</td></tr>
                <tr><td>Friday</td><td>8:00am - 5:00pm</td></tr>
                <tr><td>Saturday</td><td>8:00am - 2:00pm</td></tr>
                <tr><td>Sunday</td><td>Closed</td></tr>
              </tbody>
            </table>
            <h2>Contact</h2>
            <p><strong>Phone:</strong> <a href="tel:+14792684022">(479) 268-4022</a><br>
            <strong>Email:</strong> <a href="mailto:viccutsllc@gmail.com">viccutsllc@gmail.com</a></p>
            <div class="parking-note">
              <span class="parking-note__icon" aria-hidden="true">{ICON_PARKING}</span>
              <p><strong>Parking tip:</strong> Spots are available behind the building. We are on the 2nd floor with stair access only.</p>
            </div>
            <h2 style="margin-top:var(--space-xl)">Nearby</h2>
            <ul>
              <li>About 100 feet from Walton's 5 and 10 and The Walmart Museum</li>
              <li>Less than a mile from Crystal Bridges Museum of American Art</li>
              <li>On the downtown Bentonville square corridor</li>
            </ul>
            <p style="margin-top:var(--space-lg)"><a class="m3-button m3-button--filled" href="{DIRECTIONS_URL}" target="_blank" rel="noopener noreferrer">Get Directions</a></p>
          </div>
        </div>
      </div>
    </section>""",
    )


def privacy_page():
    return shell(
        "privacy.html",
        "Privacy | Bentonville Barber Company",
        "Privacy policy for the Bentonville Barber Company mock-up website.",
        f"""<section class="legal-hero text-center" aria-labelledby="privacy-hero-title">
      <div class="container">
        <h1 id="privacy-hero-title">Privacy Notice</h1>
        <p class="lead">This is a local mock-up site. We do not track you.</p>
      </div>
    </section>
    <section class="section" aria-label="Privacy policy content">
      <div class="container legal-content">
        <h2>What this mock-up does</h2>
        <p>This website is a static design mock-up stored locally on a computer. It does not collect, store, or transmit personal information.</p>
        <h2>Third-party services</h2>
        <p>The only external links point to the official Square Appointments booking page and public map directions. This mock-up does not load analytics, ads, or tracking scripts.</p>
        <h2>Booking</h2>
        <p>When you click "Book Now," you leave this mock-up site and visit the official Square Appointments page managed by Bentonville Barber Company. Square's privacy policy applies there.</p>
        <h2>Questions</h2>
        <p>Contact the shop directly at <a href="tel:+14792684022">(479) 268-4022</a> or <a href="mailto:viccutsllc@gmail.com">viccutsllc@gmail.com</a>.</p>
      </div>
    </section>""",
    )


def error_page():
    return shell(
        "404.html",
        "Page Not Found | Bentonville Barber Company",
        "Page not found on the Bentonville Barber Company mock-up site.",
        """<section class="legal-hero text-center" aria-labelledby="error-hero-title">
      <div class="container">
        <h1 id="error-hero-title">Page Not Found</h1>
        <p class="lead">That chair is empty. Let's get you back to a real page.</p>
        <p><a class="m3-button m3-button--filled" href="index.html">Back Home</a> <a class="m3-button m3-button--outlined" href="booking.html">Book Now</a></p>
      </div>
    </section>""",
    )


def gallery_page():
    images = [
        ("daniel-action.jpg", "Daniel mid-cut on a young client with the shop's striped cape."),
        ("drew-action.jpg", "Drew blending a fade with the geometric sunburst cape against exposed brick."),
        ("john-action.jpg", "John shaping a taper, sleeves rolled up, tattooed forearms at work."),
        ("jonny-action.jpg", "Jonny detailing a beard with the classic striped shop cape."),
        ("victor-action.jpg", "Victor finishing a cut by the window, checkered cape in place."),
        ("shop-chairs.jpg", "The full floor — classic chairs, brick walls, and downtown light."),
        ("single-chair.jpg", "A single empty barber chair ready for the next appointment."),
        ("lobby.jpg", "The waiting area: exposed brick, framed art, and a comfortable couch."),
        ("lounge.jpg", "Mid-century leather chairs and tall windows in the upstairs lounge."),
        ("sign-wall.jpg", "The shop's signature brick wall with 'Do right and fear no man.'"),
        ("cape-detail.jpg", "Close-up of the patterned sunburst cape draped over a chair."),
    ]
    grid = []
    for img, alt in images:
        grid.append(f"""<figure class="gallery-item">
            <img src="assets/images/photos/gallery/{img}" alt="{alt}" loading="lazy" decoding="async">
            <figcaption>{alt}</figcaption>
          </figure>""")
    return shell(
        "gallery.html",
        "Gallery | Bentonville Barber Company",
        "See the shop, the barbers, and the details that make Bentonville Barber Company downtown's chair.",
        f"""<section class="gallery-hero text-center" aria-labelledby="gallery-hero-title">
      <div class="container">
        <h1 id="gallery-hero-title">The Shop in Photos</h1>
        <p class="lead">Real chairs, real barbers, real downtown light.</p>
      </div>
    </section>
    <section class="section section--surface" aria-label="Photo gallery">
      <div class="container">
        <div class="photo-grid">
          {''.join(grid)}
        </div>
      </div>
    </section>""",
    )


def main():
    pages = [
        ("services.html", services_page()),
        ("team.html", team_page()),
        ("gallery.html", gallery_page()),
        ("reviews.html", reviews_page()),
        ("merch.html", merch_page()),
        ("booking.html", booking_page()),
        ("location.html", location_page()),
        ("privacy.html", privacy_page()),
        ("404.html", error_page()),
    ]
    for filename, content in pages:
        Path(filename).write_text(content)
        print(f"Generated {filename}")


if __name__ == "__main__":
    main()
