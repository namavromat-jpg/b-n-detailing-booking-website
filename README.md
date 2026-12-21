# B&N Detailing booking website

Live site: https://namavromat-jpg.github.io/b-n-detailing-booking-website/ (after GitHub Pages is turned on). `flyer.pdf` and `qr.png` are ready to print and point there.

Mobile interior and exterior car detailing in Aurora, CO. `index.html` is the whole site: prices, a booking form with a live price total, a free-quote form for big SUVs/trucks/vans, and an FAQ.

## Set up bookings
At the top of the script in `index.html`, fill in:
- `BOOKING_EMAIL`: where bookings get emailed (sent through FormSubmit; the first booking sends a confirmation email you must click)
- `PHONES`: your two numbers. Both show on the site. If `BOOKING_EMAIL` is blank, bookings open the customer's texting app with the booking typed out to the first number.

## Host it
Any static host works, for example Netlify Drop or GitHub Pages (Settings → Pages → deploy from `main`).

## Flyer + QR code
```bash
pip install segno
python3 make_flyer.py https://your-live-site-url
```
Makes `qr.png`, `flyer.html` and `flyer.pdf` (2 flyers per letter page). These are generated, so they aren't committed.
