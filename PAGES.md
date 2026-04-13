# 🌐 KanyaExplore — Website Pages Overview

A complete list of all pages in the KanyaExplore tourist portal, organized by user role.

---

## 🌍 Public Pages
*Accessible to everyone — no login required*

| # | Page | Route | Description |
|---|---|---|---|
| 1 | **Home** | `/` | Hero banner, highlights, quick search |
| 2 | **Explore / Destinations** | `/explore` | List of places, trails, lakes, scenic spots |
| 3 | **Place Detail** | `/explore/<id>` | Info, photos & map for a specific location |
| 4 | **Accommodations** | `/stay` | Browse hotels, homestays & eco-lodges |
| 5 | **Accommodation Detail** | `/stay/<id>` | Photos, amenities, price & booking button |
| 6 | **Experiences / Tours** | `/experiences` | Guided treks, cultural tours & events |
| 7 | **Tribal Marketplace** | `/marketplace` | Browse tribal handicrafts & local products |
| 8 | **Product Detail** | `/marketplace/<id>` | Single product view with buy option |
| 9 | **About** | `/about` | About KanyaExplore & its mission |
| 10 | **Contact** | `/contact` | Contact form for queries |

---

## 🔐 Authentication Pages

| # | Page | Route | Description |
|---|---|---|---|
| 11 | **Register** | `/register` | Tourist / Vendor sign up |
| 12 | **Login** | `/login` | User login |
| 13 | **Forgot Password** | `/forgot-password` | Password reset flow |

---

## 👤 Tourist Dashboard
*Accessible after tourist login*

| # | Page | Route | Description |
|---|---|---|---|
| 14 | **My Profile** | `/dashboard/profile` | View & edit personal profile |
| 15 | **My Bookings** | `/dashboard/bookings` | View accommodation & tour bookings |
| 16 | **My Orders** | `/dashboard/orders` | Marketplace purchase history |
| 17 | **Booking Checkout** | `/checkout/<id>` | Fill details & choose payment method |
| 18 | **Booking Confirmation** | `/booking/success` | Confirmation page after booking |

---

## 🏪 Vendor Dashboard
*Accessible after vendor login*

| # | Page | Route | Description |
|---|---|---|---|
| 19 | **Vendor Profile** | `/vendor/profile` | Manage business information |
| 20 | **My Listings** | `/vendor/listings` | Add / edit accommodations or products |
| 21 | **Incoming Bookings** | `/vendor/bookings` | View & manage reservations |

---

## 🛡️ Admin Dashboard
*Accessible after admin login*

| # | Page | Route | Description |
|---|---|---|---|
| 22 | **Admin Home** | `/admin` | Overview stats & analytics |
| 23 | **Manage Places** | `/admin/places` | Add / edit / delete destinations |
| 24 | **Manage Listings** | `/admin/listings` | Approve or reject vendor listings |
| 25 | **Manage Users** | `/admin/users` | View & manage all users |
| 26 | **Manage Bookings** | `/admin/bookings` | View all bookings & payment status |

---

## 📊 Summary

| Role | Pages |
|---|---|
| 🌍 Public | 10 pages |
| 🔐 Auth | 3 pages |
| 👤 Tourist | 5 pages |
| 🏪 Vendor | 3 pages |
| 🛡️ Admin | 5 pages |
| **Total** | **26 pages** |

---

## 🗺️ Suggested Build Order

1. 🏠 Home Page
2. 🔐 Register & Login
3. 🗺️ Explore & Place Detail
4. 🏡 Accommodations & Detail
5. 💳 Checkout & Booking Confirmation
6. 👤 Tourist Dashboard
7. 🏪 Vendor Dashboard
8. 🛡️ Admin Dashboard
9. 🛍️ Marketplace & Experiences

---

*Part of the KanyaExplore project — see [README.md](./README.md) for full project details.*
