# AI Roma Caffee - Final Report Diagrams

Use these Mermaid blocks directly in your report or in Mermaid Live Editor to export PNG/SVG.

## 1) System Architecture Diagram

```mermaid
flowchart LR
    C[Customer Browser]
    A[Admin Browser]
    F[Flask Application<br/>app.py]
    T[Templates + Static UI<br/>Jinja2/HTML/CSS/JS]
    AUTH[Auth Layer<br/>Flask-Login + Admin Guard]
    BIZ[Business Logic<br/>Orders, Payments, Chatbot, Recommendations]
    ORM[SQLAlchemy Models<br/>models.py]
    DB[(SQLite Database)]

    C --> T --> F
    A --> T --> F
    F --> AUTH
    F --> BIZ
    F --> ORM --> DB
```

## 2) Use Case Diagram

```mermaid
flowchart LR
    customer((Customer))
    admin((Admin))

    subgraph system[AI Roma Caffee System]
        uc1([Register Account])
        uc2([Login/Logout])
        uc3([Browse Menu])
        uc4([Add Items to Cart])
        uc5([Place Order])
        uc6([Checkout and Pay])
        uc7([View My Orders])
        uc8([Chat with AI Chatbot])
        uc9([Spin Wheel Discount])

        ua1([Admin Login])
        ua2([Add/Edit/Delete Menu Items])
        ua3([View and Update Order Status])
        ua4([Delete Orders])
        ua5([View Payment Logs])
    end

    customer --- uc1
    customer --- uc2
    customer --- uc3
    customer --- uc4
    customer --- uc5
    customer --- uc6
    customer --- uc7
    customer --- uc8
    customer --- uc9

    admin --- ua1
    admin --- ua2
    admin --- ua3
    admin --- ua4
    admin --- ua5
```

## 3) DFD Level-0 (Context Diagram)

```mermaid
flowchart LR
    customer[Customer]
    admin[Admin]
    system((AI Roma Caffee System))
    db[(SQLite DB)]

    customer -- register/login, browse, cart, order, payment, chatbot query --> system
    system -- menu, confirmations, status, chatbot reply --> customer

    admin -- menu/order management actions --> system
    system -- dashboard data and updates --> admin

    system <-- read/write --> db
```

## 4) DFD Level-1

```mermaid
flowchart TB
    C[Customer]
    A[Admin]

    P1((1.0 Authentication))
    P2((2.0 Menu Browsing))
    P3((3.0 Order Processing))
    P4((4.0 Payment Processing))
    P5((5.0 AI Services<br/>Chatbot + Suggestions))
    P6((6.0 Admin Management))

    D1[(D1 Users)]
    D2[(D2 Menu Items)]
    D3[(D3 Orders + Order Items)]
    D4[(D4 Payments)]

    C --> P1
    P1 <--> D1

    C --> P2
    P2 <--> D2

    C --> P3
    P3 <--> D3
    P3 --> P5
    P5 --> P3

    C --> P4
    P4 <--> D4
    P4 --> D3

    C --> P5
    P5 --> C

    A --> P6
    P6 <--> D2
    P6 <--> D3
    P6 <--> D4
```

## 5) ER Diagram

```mermaid
erDiagram
    USER {
        int id PK
        string username
        string email
        string password_hash
        string role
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
        string card_last_four
        string card_holder
        string upi_id
        string transaction_id
        float amount
        string status
        datetime paid_at
    }

    USER ||--o{ ORDER : places
    USER ||--o{ PAYMENT : makes
    ORDER ||--|{ ORDER_ITEM : contains
    MENU_ITEM ||--o{ ORDER_ITEM : listed_in
    ORDER ||--o| PAYMENT : has
```

## 6) Class Diagram (Backend Models)

```mermaid
classDiagram
    class User {
        +id: Integer
        +username: String
        +email: String
        +password_hash: String
        +role: String
        +set_password(password)
        +check_password(password)
    }

    class MenuItem {
        +id: Integer
        +name: String
        +description: Text
        +price: Float
        +image_url: String
        +category: String
        +is_available: Boolean
    }

    class Order {
        +id: Integer
        +user_id: Integer
        +total_price: Float
        +status: String
        +created_at: DateTime
    }

    class OrderItem {
        +id: Integer
        +order_id: Integer
        +menu_item_id: Integer
        +quantity: Integer
        +price_at_time: Float
    }

    class Payment {
        +id: Integer
        +order_id: Integer
        +user_id: Integer
        +method: String
        +transaction_id: String
        +amount: Float
        +status: String
        +paid_at: DateTime
    }

    User "1" --> "many" Order
    User "1" --> "many" Payment
    Order "1" --> "many" OrderItem
    MenuItem "1" --> "many" OrderItem
    Order "1" --> "0..1" Payment
```

## 7) Sequence Diagram (Order to Payment)

```mermaid
sequenceDiagram
    participant U as Customer
    participant UI as Menu/Checkout UI
    participant APP as Flask App
    participant DB as SQLite DB

    U->>UI: Add items to cart
    UI->>APP: POST /place_order (cart items)
    APP->>DB: Validate menu items and prices
    APP->>DB: Create Order + OrderItem rows
    DB-->>APP: order_id
    APP-->>UI: redirect /checkout/{order_id}

    U->>UI: Select payment method and submit
    UI->>APP: POST /process_payment
    APP->>APP: Validate card/UPI/COD input
    APP->>DB: Insert Payment, update order status=Paid
    DB-->>APP: Commit success
    APP-->>UI: Redirect /my_orders + success message
```

## 8) Activity Diagram (Customer Flow)

```mermaid
flowchart TD
    A([Start]) --> B[Open menu page]
    B --> C[Add items to cart]
    C --> D{Cart has items?}
    D -->|No| C
    D -->|Yes| E[Optional: spin wheel if total >= Rs 500]
    E --> F[Place order]
    F --> G[Checkout page with AI suggestions]
    G --> H[Choose payment method]
    H --> I{Validation successful?}
    I -->|No| H
    I -->|Yes| J[Payment saved and order marked Paid]
    J --> K[View in My Orders]
    K --> L([End])
```

## 9) Activity Diagram (Admin Flow)

```mermaid
flowchart TD
    A([Start]) --> B[Admin login]
    B --> C{Role is admin?}
    C -->|No| X[Access denied / redirect home]
    C -->|Yes| D[Open admin dashboard]
    D --> E{Choose action}
    E --> F[Add/Edit/Delete menu item]
    E --> G[Update order status]
    E --> H[Delete order]
    E --> I[View payment logs]
    F --> J[(Database updated)]
    G --> J
    H --> J
    I --> K([End])
    J --> K
    X --> K
```

