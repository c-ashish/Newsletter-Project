# Workflow Diagram

## Public Product Flow

```mermaid
flowchart TD
    A["Visitor opens Life Lately home page"] --> B["Reads product promise and tagline"]
    B --> C["Views tutorial or about page"]
    C --> D["Registers or logs in"]
    D --> E["Dashboard"]
```

## Album And Newsletter Flow

```mermaid
flowchart TD
    A["Admin registers or logs in"] --> B["Create album"]
    B --> C["Enter album name and required Google Drive folder link"]
    C --> D["Admin membership is created"]
    D --> E["Invite friends by name and email"]
    E --> F["Optionally promote active member to admin"]
    F --> G["Friends register or log in"]
    G --> H["Friends join album through invite link"]
    H --> I["Admin selects year and month"]
    I --> J["App ensures monthly folder record exists"]
    J --> K["App ensures member folder records exist"]
    K --> L["Members upload monthly photos"]
    L --> M["Admin reviews upload status and photos"]
    M --> N["Admin names newsletter and chooses format"]
    N --> O["App creates one section per active member"]
    O --> P["Admin edits title, format, intro, notes, and closing note"]
    P --> Q["Admin previews newsletter on album page"]
    Q --> R{"Ready to publish?"}
    R -- "No" --> P
    R -- "Yes" --> S["Admin opens full newsletter or downloads PDF"]
    S --> T["Admin sends newsletter"]
    T --> U["App records send history"]
    U --> V["Sent recipients show check marks"]
```

## Storage Flow

```mermaid
flowchart LR
    A["Album Google Drive URL"] --> B["Stored on Album"]
    B --> C["Drive folder ID extracted"]
    C --> D["Album/month/member folders created"]
    E["Photo upload"] --> F{"Drive enabled?"}
    F -- "Yes" --> G["Upload to Google Drive"]
    F -- "No" --> H["Local development fallback"]
    G --> I["PhotoUpload database record"]
    H --> I
```

## Permission Flow

```mermaid
flowchart TD
    A["Incoming request"] --> B{"Logged in?"}
    B -- "No" --> C["Redirect to login"]
    B -- "Yes" --> D{"Album route?"}
    D -- "No" --> E["Continue"]
    D -- "Yes" --> F{"Active album member?"}
    F -- "No" --> G["403 Forbidden"]
    F -- "Yes" --> H{"Admin route?"}
    H -- "No" --> I["Allow member action"]
    H -- "Yes" --> J{"Role is admin?"}
    J -- "No" --> G
    J -- "Yes" --> K["Allow admin action"]
```
