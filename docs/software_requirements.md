# Software Requirements Document - Outpost

## 1. Introduction

This document provides a detailed analysis of the Outpost application, focusing on its interfaces, use cases, and database schema.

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

The application provides a RESTful API for programmatic access to the data.

### 3.1. REST API

The API is versioned under `/api/v1`.

*   **`/api/v1/taxonomies`**: Lists all taxonomies.
*   **`/api/v1/services`**: Lists all services. Can be filtered and searched.
*   **`/api/v1/services/:id`**: Retrieves a single service.
*   **`/api/v1/me`**: Retrieves information about the currently authenticated user.

### 3.2. OAuth 2.0 Provider

The application can act as an OAuth 2.0 provider, allowing external applications to authenticate users and access the API on their behalf. This is implemented using the `doorkeeper` gem.

## 4. Use Cases

### 4.1. Community User Use Cases

*   **As a service provider, I want to create an account so that I can list my services on the directory.**
*   **As a service provider, I want to add a new service to my organisation so that people can find it.**
*   **As a member of the public, I want to search for services by name, category, or location so that I can find the help I need.**
*   **As a user, I want to provide feedback on a service so that the service provider can improve their offering.**

### 4.2. Admin User Use Cases

*   **As an administrator, I want to approve new services so that they become visible on the public website.**
*   **As an administrator, I want to manage the list of taxonomies so that services can be categorized consistently.**
*   **As an administrator, I want to view the activity on the platform so that I can monitor its usage.**
*   **As an administrator, I want to manage user accounts so that I can control access to the system.**

### 4.3. API Use Cases

*   **As a developer of a partner application, I want to retrieve a list of services so that I can display them in my own application.**
*   **As a data analyst, I want to extract data from the API so that I can perform analysis on the services offered in the community.**

## 5. Database Schema

The database schema is defined using ActiveRecord migrations. The key tables are:

*   **`services`**: The central table, containing information about each service. It has relationships with organisations, locations, taxonomies, and users.
*   **`organisations`**: Contains information about the organisations that provide the services. Each service belongs to an organisation.
*   **`locations`**: Stores the physical locations where services are offered. Services can have multiple locations.
*   **`users`**: Stores user account information. Users can be associated with organisations and can watch services.
*   **`taxonomies`**: A hierarchical table for categorizing services.
*   **`contacts`**: Stores contact information for services.
*   **`ofsted_items`**: Stores data imported from the Ofsted API.
*   **`oauth_applications`**, **`oauth_access_grants`**, **`oauth_access_tokens`**: Tables used by the Doorkeeper gem to provide OAuth 2.0 functionality.

A more detailed view of the schema can be found in the `db/schema.rb` file.
