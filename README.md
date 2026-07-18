# Electro Zone

Electronics marketplace built with Django 6.0. Live at `/` after running the development server.

## Features

- Product catalog with detail pages and price badges
- Comment system on products (name, body, optional email)
- Contact form with database storage (`ContactMessage` model)
- User registration via `RegistrationForm` (extends Django's `UserCreationForm`, requires email)
- About page with brand story and mission statement
- Empty state ("Coming Soon") when no products exist
- Scroll-reveal animations via `IntersectionObserver`; `prefers-reduced-motion` fallback reveals all content immediately
- Shared dark green navbar with auto-active link detection (`request.resolver_match.url_name`)
- Shared 4-column footer (brand/tagline, quick links, contact with icons, social with brand-specific hover colors)
- Custom SVG logo (circuit-bolt icon) replaces third-party icon dependency
- Responsive Bootstrap 5.3 layout, Bootstrap Icons 1.11.3

## Models

| Model | Fields |
|---|---|
| `Post` | `name`, `slug` (unique), `descrip`, `price`, `imgs`, `date_added` |
| `ContactMessage` | `name`, `email`, `subject`, `message`, `date_sent` |
| `Comment` | `post` (FK), `name`, `email`, `body`, `created_on` |

## URLs

| Name | Path | View |
|---|---|---|
| `home` | `/` | `index` |
| `about` | `/about/` | `about` |
| `services` | `/services/` | `services` |
| `contact` | `/contact/` | `contact_view` |
| `signup` | `/signup/` | `signup_view` |
| `post_detail` | `/<slug:slug>/` | `post_detail` |

## Forms

- **ContactForm** — `name`, `email`, `subject`, `message`
- **CommentForm** — `name`, `email`, `body`
- **RegistrationForm** — `username`, `email`, `password1`, `password2`

## Static assets

| File | Purpose |
|---|---|
| `static/css/style2.css` | All `.ez-*` styles (1251 lines) |
| `static/js/action.js` | Scroll-reveal IntersectionObserver (46 lines, no dependencies) |
| `static/images/logo.svg` | Custom circuit-bolt brand icon |

## Tests

9 tests pass (Django `TestCase`, real test database):

```
IndexViewTests
  test_lists_posts_in_context
  test_shows_empty_state_when_no_products
ServicesViewTests
  test_shows_all_posts
PostDetailViewTests
  test_valid_slug_renders_post
  test_unknown_slug_returns_404
  test_submits_comment_and_redirects
ContactViewTests
  test_saves_message_on_valid_post
SignupViewTests
  test_creates_user_on_valid_post
  test_rejects_mismatched_passwords
```

Run with: `python manage.py test blog`

## Quick start

```sh
python manage.py migrate
python manage.py runserver
```

Navigate to http://localhost:8000.

## Dependencies

- Django 6.0 (with auth, messages, session middleware)
- Bootstrap 5.3.3 (CDN)
- Bootstrap Icons 1.11.3 (CDN)

No other third-party packages.
