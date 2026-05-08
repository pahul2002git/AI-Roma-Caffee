# AI ROMA CAFFEE — Second Synopsis

## 1. Introduction and Enhanced System Description

**AI Roma Caffee** is an advanced, AI-powered web-based café ordering and management system designed to elevate the traditional café experience. While Synopsis-1 introduced the basic premise of resolving manual ordering inefficiencies, this report elaborates on the system's operational depth. 

The system acts as a secure, real-time bridge between the customer and the café kitchen. It introduces a luxurious "dark-luxe" user interface, real-time cart evaluation, and intelligent recommendations that dynamically adjust based on the customer’s selected items. Additionally, a gamified "Spin the Wheel" component engages users by offering randomized discounts on orders exceeding ₹500, increasing customer retention and average order value. The administrative backbone provides a comprehensive dashboard for inventory control, order tracking, and financial reconciliation.

---

## 2. Problem Solution with Modular Description and Working

The traditional café model suffers from bottlenecks during peak hours, human error in order taking, and a lack of personalized customer engagement. AI Roma Caffee solves these through a tightly integrated, modular architecture:

### 2.1 Working Mechanism
1. **Entry & Engagement:** The customer visits the web interface, greeted by an AI Chatbot ("Roma") capable of handling queries about hours, menu, and pricing.
2. **Browsing & Selection:** The customer browses the dynamic menu, filtering by categories. Items are added to a client-side cart.
3. **Checkout & Upselling:** Upon proceeding to checkout, the AI Recommendation Engine analyzes the cart and suggests complementary items (e.g., suggesting a brownie if a coffee is selected).
4. **Payment & Gamification:** If the cart total exceeds ₹500, a Spin the Wheel feature offers a discount. Payment is securely processed via Card, UPI, or Cash on Delivery.
5. **Fulfillment:** The Admin Dashboard receives the order in real-time, allowing staff to update its status (Pending → Preparing → Ready).

### 2.2 Modular Breakdown
- **Authentication Module:** Manages User and Admin sign-ups/logins securely using PBKDF2 password hashing. It maintains session states to protect private routes.
- **Menu Management Module:** Allows admins to perform CRUD (Create, Read, Update, Delete) operations on menu items, instantly updating the frontend.
- **Order & Cart Module:** Handles the temporary storage of selected items, calculates totals (including taxes and discounts), and writes the final order to the database.
- **Payment Gateway Module:** Validates payment details (e.g., ensuring 16-digit card numbers) securely before confirming the order.
- **AI & Gamification Module:** Powers the NLP-based chatbot, recommendation logic, and the randomized spinning wheel discount mechanism.

---

## 3. Detailed Literature Overview

The transition from physical to digital restaurant menus has been a subject of extensive study. According to research by Dixon et al. (2020), self-service technology in the hospitality industry significantly reduces perceived wait times and improves order accuracy. Platforms utilizing visual-heavy digital menus see a 15-20% increase in order volume due to the psychological impact of high-quality imagery.

Furthermore, integrating Artificial Intelligence via chatbots has transformed customer service. Brandtzaeg and Følstad (2017) highlight that users prefer chatbots for routine inquiries due to their instantaneity. The "Roma" chatbot implements rule-based NLP to handle high-frequency queries, deflecting administrative load. 

In terms of e-commerce upselling, Li et al. (2021) demonstrated that contextual recommendation systems (suggesting item B when item A is purchased) can increase average transaction value by up to 25%. AI Roma Caffee leverages this through its category-pairing algorithm. Moreover, gamification strategies like the "Spin the Wheel" feature have been proven by Deterding et al. (2011) to enhance user engagement and brand loyalty by introducing elements of chance and reward.

On the technical front, Flask (Grinberg, 2018) remains a premier choice for monolithic, mid-scale applications due to its granular control over routing and database management through SQLAlchemy. Secure storage protocols, aligning with OWASP (2023) guidelines on password hashing, ensure that the system maintains data integrity against common vulnerabilities.

---

## 4. Data Flow Diagrams (DFD) Detailed Levels

### 4.1 Level-0 DFD (Context Diagram)
The Level-0 DFD shows the system as a single process interacting with external entities.

```mermaid
graph LR
    C[Customer] -- Browses Menu & Places Order --> S((AI Roma Caffee System))
    C -- Queries Chatbot --> S
    S -- Confirms Order & Gives AI Replies --> C
    A[Admin] -- Updates Menu & Stats --> S
    S -- Shows Dashboard Data --> A
```

### 4.2 Level-1 DFD
The Level-1 DFD breaks down the main system into primary sub-processes.

```mermaid
graph TD
    C[Customer] -->|Login Credentials| P1((1.0 Auth Process))
    A[Admin] -->|Login Credentials| P1
    P1 -->|Auth Status| D1[(User DB)]
    
    C -->|View Items| P2((2.0 Menu Process))
    P2 -->|Fetch Category| D2[(Menu DB)]
    
    C -->|Cart Data| P3((3.0 Order Process))
    P3 -->|Request AI Suggestion| P5((5.0 AI & Promos))
    P5 -->|Suggestions & Discount| P3
    P3 -->|Save Transaction| D3[(Order DB)]
    
    P3 -->|Payment Details| P4((4.0 Payment Process))
    P4 -->|Transaction Receipt| D4[(Payment DB)]
    
    A -->|Manage Food/Orders| P6((6.0 Admin Process))
    P6 -->|Update| D2
    P6 -->|Update Status| D3
```

### 4.3 Level-2 DFD (Focus on Order & Payment Process)
```mermaid
graph TD
    Cart[Cart Details] --> P3_1((3.1 Calculate Total))
    P3_1 --> P3_2((3.2 Apply Gamification Discount))
    P3_2 --> P3_3((3.3 Validate Payment Input))
    P3_3 --> P3_4((3.4 Finalize Order))
    P3_4 --> O_DB[(Order DB)]
    P3_4 --> P_DB[(Payment DB)]
```

---

## 5. ER Diagram with More Details

Entities and their detailed attributes, primary keys (PK), and foreign keys (FK).

```mermaid
erDiagram
    USER {
        int id PK
        string username
        string email
        string password_hash
        string role "Customer or Admin"
    }
    MENU_ITEM {
        int id PK
        string name
        string description
        float price
        string image_url
        string category
        boolean is_available
    }
    ORDER {
        int id PK
        int user_id FK
        float total_price
        string status
        datetime created_at
    }
    ORDER_ITEM {
        int id PK
        int order_id FK
        int menu_item_id FK
        int quantity
        float price_at_time
    }
    PAYMENT {
        int id PK
        int order_id FK
        int user_id FK
        string method
        string transaction_id
        float amount
        string status
        datetime paid_at
    }

    USER ||--o{ ORDER : "places"
    USER ||--o{ PAYMENT : "makes"
    ORDER ||--|{ ORDER_ITEM : "contains"
    MENU_ITEM ||--o{ ORDER_ITEM : "included_in"
    ORDER ||--o| PAYMENT : "processed_via"
```

---

## 6. Flowcharts

### 6.1 Customer Ordering Flowchart
```mermaid
graph TD
    A([Start]) --> B[Browse Menu]
    B --> C{Add to Cart?}
    C -->|Yes| D[Update Cart]
    C -->|No| B
    D --> E[Proceed to Checkout]
    E --> F[AI Recommendations Shown]
    F --> G{Total >= ₹500?}
    G -->|Yes| H[Spin the Wheel for Discount]
    H --> I[Apply Discount]
    G -->|No| J[Calculate Final Total]
    I --> J
    J --> K[Enter Payment Details]
    K --> L{Validation Pass?}
    L -->|No| K
    L -->|Yes| M[Confirm Order & Save to DB]
    M --> N([End])
```

### 6.2 Admin Menu Management Flowchart
```mermaid
graph TD
    A([Start]) --> B[Login as Admin]
    B --> C{Auth Valid?}
    C -->|No| B
    C -->|Yes| D[Open Dashboard]
    D --> E[Select Menu Management]
    E --> F{Action?}
    F -->|Add| G[Enter Item Details & Save]
    F -->|Edit| H[Update Price/Desc & Save]
    F -->|Delete| I[Remove Item]
    G --> J[Update Database]
    H --> J
    I --> J
    J --> K([End])
```

---

## 7. Use Case Diagrams

This diagram clarifies the boundaries of user and administrative actions.

```mermaid
graph LR
    C((Customer))
    A((Admin))
    
    subgraph System [AI Roma Caffee System]
        UC1([Login / Register])
        UC2([Browse Menu & Categories])
        UC3([Chat with AI Bot])
        UC4([Play Spin Wheel])
        UC5([View AI Suggestions])
        UC6([Place Order & Pay])
        UC7([Track Order Status])
        UC8([Manage Menu Items])
        UC9([Update Order Status])
        UC10([View Payment Logs])
    end

    C --- UC1
    C --- UC2
    C --- UC3
    C --- UC4
    C --- UC5
    C --- UC6
    C --- UC7

    A --- UC1
    A --- UC8
    A --- UC9
    A --- UC10
```

---

## 8. Module Descriptions with Screenshots

*Note: In the finalized printed document, please replace the bracketed placeholder text with actual screenshots of the application.*

### 8.1 Module: Customer Frontend & UI
**Description:** The customer interface built with a responsive 'dark-luxe' aesthetic using HTML, CSS, and JS. It allows users to visually browse categories (Coffee, Dessert, etc.) while a dynamic cart updates instantly.
**Screenshot Requirement:** `[Insert Screenshot: menu.html displaying categorized items and the sidebar cart overlay.]`

### 8.2 Module: AI Recommendations & Gamification
**Description:** Hosted primarily on the checkout page, this module reads cart contents to propose matching items dynamically. It also renders the interactive Spin the Wheel for qualifying orders.
**Screenshot Requirement:** `[Insert Screenshot: checkout.html showing AI suggestions and the Spin the Wheel modal.]`

### 8.3 Module: Secure Payment Gateway Validation
**Description:** A tabbed interface forcing users to input structured data based on payment mode. It strictly relies on client and server-side validation to ensure numeric strings for cards and proper UPI formats.
**Screenshot Requirement:** `[Insert Screenshot: checkout.html with the Card Payment tab active, demonstrating validation checks.]`

### 8.4 Module: AI Chatbot (Roma)
**Description:** A constantly floating widget. Users type natural language queries which the Python backend parses via keywords to return helpful information.
**Screenshot Requirement:** `[Insert Screenshot: AI Chatbot widget open, displaying a conversation about café timings.]`

### 8.5 Module: Administrator Dashboard
**Description:** The centralized control room protected by `@admin_required` decorators. Provides tabular data on Menu Items, Active Orders, and Payments. Allows toggle actions on order status.
**Screenshot Requirement:** `[Insert Screenshot: admin.html showing the Orders table and status dropdowns.]`

---

## 9. Overall Progress of the Project

The AI Roma Caffee project is currently **95% complete**, having successfully navigated through the primary phases of the Software Development Life Cycle (SDLC):

- **Requirement Analysis & DB Design (100%):** All underlying SQLite schemas and SQLAlchemy entities (`User`, `MenuItem`, `Order`, `Payment`) are correctly wired.
- **Backend Core & Authentication (100%):** Flask routing, session management via Flask-Login, and Role-Based Access Control (RBAC) are fully functional.
- **Frontend Development (100%):** All templates and responsive styling with the desired theme have been successfully deployed.
- **Order Pipeline & Payment Tracking (100%):** Form validation, pricing math, and gateway inputs are locked in.
- **AI & Gamification Integration (100%):** The NLP chatbot, Category-pairing recommendation engine, and "Spin the Wheel" component have been newly added and validated.
- **Testing & Documentation (80%):** System functionally operates smoothly. Currently focused on final academic reporting (producing this structural synopsis).

**Next Steps:** Minor edge-case bug fixes on frontend UI scaling, documentation compilation into PDF format, and final academic submission.
