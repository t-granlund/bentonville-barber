# Square Go / Square Appointments Integration Research Notes

Date: 2026-07-13
Researcher: web-puppy (session: square-go-research)

## Key Findings

### 1. Public, no-auth API endpoints
**No.** Square Go and Square Appointments do not expose public, unauthenticated REST endpoints for service catalog, staff, availability, or bookings. The authenticated Bookings API exists for server-to-server use only.

### 2. Embeddable booking widget
Square Appointments (the seller product behind Square Go) provides a generated booking button and an iframe-based embed widget. These are configured in the Square Dashboard at:
`Appointments > Online Booking > Channels > Add your booking flow to an existing site`

Square Go itself is a consumer iOS discovery app and does not provide embeddable widgets.

### 3. Deep-link URL format
The booking URL is generated per seller in the dashboard. Typical pattern:
`https://<business-slug>.square.site/booking`

Service/staff-specific pages are created via Advanced Widgets in the Square Dashboard; there is no documented public URL parameter format for pre-selecting service/staff/time.

### 4. Rate limits, CORS, authentication
- Bookings API requires OAuth access token with scopes like `APPOINTMENTS_READ`, `APPOINTMENTS_WRITE`.
- Designed server-to-server; browser calls fail and would expose credentials.
- Hosted widget/button requires no customer authentication and has no CORS issues because it links to/loads from Square's domain.

### 5. Recommended approach
For a static local-business marketing site: use the official Square Appointments booking button or iframe embed generated from the Square Dashboard. Do not call Square APIs from the browser.

## References

| Topic | URL |
|-------|-----|
| Square Go help | https://squareup.com/help/us/en/article/8025-get-started-with-square-go |
| Square Go consumer site | https://squarego.app/ |
| Square Appointments online booking setup | https://squareup.com/help/us/en/article/5355-set-up-online-booking-with-square-appointments |
| Invite customers to book online | https://squareup.com/help/us/en/article/5399-invite-customers-to-book-online |
| Customize Square Online booking site | https://squareup.com/help/us/en/article/7243-customize-your-square-online-booking-site |
| Bookings through Instagram/Facebook | https://squareup.com/help/us/en/article/7389-receive-appointment-bookings-through-instagram-facebook |
| Reserve with Google | https://squareup.com/help/us/en/article/6567-set-up-reserve-with-google |
| Square Developer — Bookings API | https://developer.squareup.com/reference/square/bookings-api |
| Square Developer — Bookings API Guide | https://developer.squareup.com/docs/bookings-api/what-it-is |
| Square Seller Community — embed widget | https://community.squareup.com/t5/Appointments-Bookings/Embed-the-Appointments-Booking-Widget-on-your-Website/m-p/35243 |
