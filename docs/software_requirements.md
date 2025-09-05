# Software Requirements Document - Outpost

## 1. Introduction

### 1.1. System Overview
Outpost is a standards-driven service management application, API, and a comprehensive set of admin tools for managing records about local community services, groups, and activities. It is designed to be a central directory for these services, providing a single source of truth for community service information.

Outpost is part of the Outpost Platform, which also includes a separate API component and Scout, a directory application. It can function as a standalone service directory or as part of this larger ecosystem.

The system is a web-based application with a server-side rendered frontend for community and admin users, and a JSON API for programmatic access. It uses a PostgreSQL database for its primary data store and can use MongoDB for a public index for the API.

### 1.2. Stakeholders
*   **Community Users:** Members of the public looking for services.
*   **Service Providers:** Organisations that list their services on the platform.
*   **Administrators:** Users who manage the data and the platform itself.
*   **Developers:** The team responsible for building and maintaining the application.

## 2. User Interfaces

The application provides two main user interfaces: one for community users and one for administrators.

### 2.1. Community User Interface

This interface is for public users and service providers.

*   **Organisations:** Users can view a list of organisations, and create and edit their own organisations.
*   **Services:** Users can create, view, and edit services associated with their organisation.
*   **Feedback:** Users can provide feedback on services.
*   **Authentication:** Users can register, log in, and manage their accounts.

### 2.2. Admin User Interface

This interface is for administrators to manage the platform.

*   **Dashboard:** An overview of the application's status.
*   **Services:** Full CRUD (Create, Read, Update, Delete) functionality for services, including managing watches, notes, and versions.
*   **Organisations:** Full CRUD functionality for organisations.
*   **Locations:** Management of service locations.
*   **Taxonomies:** Management of service categories.
*   **Users:** Management of user accounts.
*   **Ofsted Integration:** Viewing and managing data from the Ofsted feed.
*   **Settings:** Configuration of the application.

## 3. API Interfaces

The application provides a versioned, RESTful API for programmatic access to the data.

### 3.1. Authentication
The API uses OAuth 2.0 for authentication. Clients must obtain an access token and include it in the `Authorization` header of their requests as a Bearer token.

`Authorization: Bearer <YOUR_ACCESS_TOKEN>`

### 3.2. Endpoints

All endpoints are prefixed with `/api/v1`.

#### Get Taxonomies
*   **Request:** `GET /api/v1/taxonomies`
*   **Description:** Retrieves a list of all taxonomies (categories).
*   **Example Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Activities",
    "slug": "activities",
    "parent_id": null
  },
  {
    "id": 2,
    "name": "Sports",
    "slug": "sports",
    "parent_id": 1
  }
]
```

#### Get SEND Needs
*   **Request:** `GET /api/v1/send_needs`
*   **Description:** Retrieves a list of all Special Educational Needs and Disabilities (SEND) needs.
*   **Example Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Visual Impairment",
    "slug": "visual-impairment"
  },
  {
    "id": 2,
    "name": "Hearing Impairment",
    "slug": "hearing-impairment"
  }
]
```

#### Get Suitabilities
*   **Request:** `GET /api/v1/suitabilities`
*   **Description:** Retrieves a list of all suitabilities.
*   **Example Response (200 OK):**
```json
[
    {
        "id": 1,
        "name": "Wheelchair accessible",
        "slug": "wheelchair-accessible"
    }
]
```

#### Get Accessibilities
*   **Request:** `GET /api/v1/accessibilities`
*   **Description:** Retrieves a list of all accessibilities.
*   **Example Response (200 OK):**
```json
[
    {
        "name": "Wheelchair accessible",
        "slug": "wheelchair-accessible"
    }
]
```

#### Get Services
*   **Request:** `GET /api/v1/services`
*   **Description:** Retrieves a paginated list of all services.
*   **Query Parameters:**
    *   `page`: The page number for pagination.
    *   `search`: A search term to filter services by name or description.
    *   `in_taxonomy`: An array of taxonomy IDs to filter by.
*   **Example Response (200 OK):**
```json
{
  "services": [
    {
      "id": 1,
      "updated_at": "2023-10-27T10:00:00.000Z",
      "name": "Community Gardening Club",
      "description": "A club for local residents to learn about gardening.",
      "url": "http://example.com/gardening-club",
      "visible_from": "2023-01-01T00:00:00.000Z",
      "visible_to": null,
      "min_age": 18,
      "max_age": null,
      "needs_referral": false,
      "free": true,
      "created_at": "2023-01-15T14:30:00.000Z",
      "status": "active",
      "directories": [
          {
              "name": "Community",
              "label": "community"
          }
      ],
      "locations": [
        {
          "id": 1,
          "name": "Community Hall",
          "latitude": 51.5074,
          "longitude": -0.1278,
          "address_1": "123 Main Street",
          "city": "London",
          "postal_code": "SW1A 1AA"
        }
      ],
      "taxonomies": [
        {
          "id": 1,
          "name": "Activities",
          "slug": "activities",
          "parent_id": null
        }
      ]
    }
  ],
  "meta": {
    "total_pages": 10,
    "current_page": 1,
    "total_count": 98
  }
}
```

#### Get a Single Service
*   **Request:** `GET /api/v1/services/:id`
*   **Description:** Retrieves a single service by its ID.
*   **Example Response (200 OK):**
```json
{
  "service": {
    "id": 1,
    "updated_at": "2023-10-27T10:00:00.000Z",
    "name": "Community Gardening Club",
    "description": "A club for local residents to learn about gardening.",
    "url": "http://example.com/gardening-club",
    "visible_from": "2023-01-01T00:00:00.000Z",
    "visible_to": null,
    "min_age": 18,
    "max_age": null,
    "needs_referral": false,
    "free": true,
    "created_at": "2023-01-15T14:30:00.000Z",
    "status": "active",
    "organisation": {
      "id": 1,
      "name": "Local Council",
      "description": "The local government body."
    },
    "locations": [
        {
          "id": 1,
          "name": "Community Hall",
          "latitude": 51.5074,
          "longitude": -0.1278,
          "address_1": "123 Main Street",
          "city": "London",
          "postal_code": "SW1A 1AA"
        }
    ]
  }
}
```

#### Get Current User
*   **Request:** `GET /api/v1/me`
*   **Description:** Retrieves information about the currently authenticated user.
*   **Example Response (200 OK):**
```json
{
  "id": 1,
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "admin": false,
  "organisation_id": 5
}
```

## 4. Use Cases
*This section remains the same as the previous version.*

## 5. Database Schema
*This section remains the same as the previous version.*
