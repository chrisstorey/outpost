# Arc42 Documentation - Outpost

## 1. Introduction and Goals

This document provides a comprehensive architectural overview of the Outpost application.

### 1.1. Requirements Overview

Outpost is a standards-driven service management application, API, and a comprehensive set of admin tools for managing records about local community services, groups, and activities. It is designed to be a central directory for these services.

### 1.2. Quality Goals

*   **Usability:** The system should be easy to use for both community users and administrators.
*   **Maintainability:** The codebase should be easy to understand, modify, and extend.
*   **Reliability:** The application should be stable and available.
*   **Interoperability:** The application should be able to integrate with other systems via its API and data feeds.

### 1.3. Stakeholders

*   **Community Users:** Members of the public looking for services.
*   **Service Providers:** Organisations that list their services on the platform.
*   **Administrators:** Users who manage the data and the platform itself.
*   **Developers:** The team responsible for building and maintaining the application.

## 2. Constraints

*   **Technology Stack:** The application is built using Ruby on Rails, PostgreSQL, and optionally MongoDB.
*   **Deployment Environment:** The application is designed to be deployed on a 12-factor app hosting platform like Heroku. A Docker-based deployment is also supported.
*   **External Integrations:** The application integrates with the Ofsted API for service data.

## 3. Scope and Context

### 3.1. Business Context

Outpost is part of the Outpost Platform, which also includes a separate API component and Scout, a directory application. It can function as a standalone service directory or as part of this larger ecosystem.

### 3.2. Technical Context

The system is a web-based application with a server-side rendered frontend for community and admin users, and a JSON API for programmatic access. It uses a PostgreSQL database for its primary data store and can use MongoDB for a public index for the API.

## 4. Solution Strategy

The application follows a standard monolithic architecture, which is typical for Ruby on Rails applications. The core logic is contained within a single codebase, with a clear separation of concerns between the web application, the admin interface, and the API.

## 5. Building Block View

The application is structured as a standard Ruby on Rails project:

*   **`app/`**: Contains the core application logic, including models, views, and controllers.
    *   **`app/models`**: Defines the data models and business logic. Key models include `Service`, `Organisation`, and `User`.
    *   **`app/controllers`**: Handles incoming web requests and orchestrates the response. There are separate namespaces for `admin`, `api`, and community user controllers.
    *   **`app/views`**: Contains the templates for the user interface.
*   **`config/`**: Contains configuration files, including `routes.rb` which defines the application's URL structure.
*   **`db/`**: Contains the database schema and migrations.
*   **`lib/`**: Contains library code and tasks.

## 6. Runtime View

A typical runtime scenario would be a user accessing the website. The request would be routed by the webserver (e.g., Puma) to the Rails application. The `routes.rb` file would determine which controller and action to invoke. The controller would then interact with the models to retrieve or update data, and then render a view to be sent back to the user's browser.

API requests follow a similar flow, but instead of rendering an HTML view, the controller would serialize the data to JSON.

## 7. Deployment View

The application is designed for deployment on a 12-factor app hosting platform like Heroku. It can also be deployed using Docker. The deployment process involves:

1.  Installing dependencies (`bundle install`, `yarn install`).
2.  Running database migrations (`rails db:migrate`).
3.  Starting the web server (`puma`).

## 8. Cross-cutting Concepts

*   **Authentication and Authorization:** Devise is used for user authentication. Authorization is handled through custom logic in the controllers and models. Doorkeeper is used for OAuth 2.0 provider functionality.
*   **Data Validation:** ActiveRecord validations are used to ensure data integrity.
*   **Search:** The application uses `pg_search` for full-text search capabilities.
*   **Background Jobs:** The application uses background jobs for tasks like sending emails and updating search indexes.

## 9. Design Decisions

*   **Monolithic Architecture:** A monolithic architecture was chosen for its simplicity and ease of development, which is a good fit for a small to medium-sized team.
*   **Ruby on Rails:** Rails provides a productive environment for building web applications, with a rich ecosystem of gems and a strong community.
*   **PostgreSQL:** A powerful and reliable open-source relational database.

## 10. Quality Scenarios

*   **A new service is added:** A community user fills out a form to add a new service. The data is validated and saved to the database. The user receives a confirmation message.
*   **An administrator searches for a service:** An administrator uses the search functionality to find a service by name. The application returns a list of matching services.
*   **An external application retrieves data from the API:** An external application makes an authenticated request to the API to retrieve a list of services. The API returns the data in JSON format.

## 11. Risks and Technical Debt

*   **Scalability:** As a monolithic application, scaling may become a challenge as the number of users and services grows.
*   **Frontend Complexity:** The frontend is built with a mix of server-side rendered views and JavaScript. As the application grows, managing the frontend code could become more complex.
*   **Test Coverage:** While there are tests in place, the code coverage could be improved to ensure the reliability of the application.

## 12. Glossary

*   **Service:** A community service, group, or activity.
*   **Organisation:** An organisation that provides services.
*   **Taxonomy:** A classification system for services.
*   **Ofsted:** Office for Standards in Education, Children's Services and Skills. A source of data for some services.
*   **OAuth:** An open standard for access delegation, used for the API.
*   **API:** Application Programming Interface. Allows other applications to interact with Outpost.
