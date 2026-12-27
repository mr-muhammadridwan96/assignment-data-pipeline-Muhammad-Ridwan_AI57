```mermaid
flowchart TD
    A["Raw Dataset<br/>automobileEDA_dirty_training.csv"]
    B["Read Data<br/>read_data()"]
    C["Inspect Data<br/>inspect_data()"]
    D["Data Cleaning<br/>clean_data()"]
    E["Data Transformation<br/>transform_data()"]
    F["Save Data<br/>save_data()"]
    G["Processed Dataset<br/>automobileEDA_processed.csv"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```