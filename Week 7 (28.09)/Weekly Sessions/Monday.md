### NoSQL Revision

**NoSQL** - for documents that don't cover a consistent format, and is non-relational

**4 main types of databases** 
- Key Values Stores - simple key value pairs, giant dictionary
- Documents - semi-structured documents as JSON (MongoDB)
- Wide-columns - data in rows and dynamic columns in column families
- Graph databases -  interconnected network elements consisting of nodes

**NoSQL - horizontally scalable because of Sharding**
- Breaks up the database into different smaller pieces and you can store this across different machines or data storages

**MongoDB keeps track using a configure server** 
- All information about the location of certain, with a *replica set* in it

**Replica set**
- A set containing information about where everything is stored, just a copy of the headings/ titles 
- One primary server and 2 secondaries that it is replicated onto

**Data modelling in NoSQL**
- **Referencing** - referencing other documents in the information stores on each
- **Embedding** - document in a document in a document

**Schema on Read (Flexible) vs Schema on Write (Inflexible)**
- **Schema** - the point where you apply the template you use
- **Read** - the data goes in any format and the structure is used during reading
- **Write** - the data goes into a pre-structured database i.e. table

**Database**
- Data storage where you can interact with the data: adding, removing, reading

**Data Warehouse**
- Differs with only analytic information built in, can contain several databases 

**Data Bricks**
- Platform to connect to databases, but can do a lot more
- Data processing and analytics cloud platform for working with data
- Data connection between any data storage methods


### Apache Spark and Big Data

**What makes data Big**
**Writing real PySpark**
**Brief look at Hadoop ecosystem**

#### Big Data
Big Data is large, fast-moving, or varied such that single machine tools and approaches fail to handle it, and the only way to handle is through several systems with distributed information across all. 


**Where is all of this data coming from**
- Social Media
- Governmental Data
- Barcodes for checkouts
- RFID supply chain tags
- Phones masts
- Web Traffic

**Enablers of Big Data**
- Commodity Hardware - off-the-shelf machines that can work with Big Data tools
- Reduced Storage cost 
- Open Source 
- Web-Based Companies - increase supply and demand for data-driven products

**What is it used for**
- Targeted Advertising
- Fraud Prevention and Detection
- Healthcare Research
- Machine Learning
- Predicting Equipment Failure

**Five *V*'s**

***Volume*** - Hundreds of TB's or PB
***Variety*** - Many formats at once
***Velocity*** - Large volumes in a small time window
***Veracity*** - Raw unfiltered and full of discrepancies
***Variability*** - How often of structure or meaning changes

**How do we process Big Data at scale?**

Hadoop and Spark are both distributed processing engines, software that can run several machines in parallel to complete one massive job in several split pieces.

Hadoop Pioneered Big Data Handling/ Spark is now faster and more flexible 

#### Hadoop methods
**Hadoop Distributed File System (HDFS)**- splits data into blocks then duplicates blocks onto two servers for data protection

**Map Reduce** - Split big actions closer to the data, a little bit of processing on each machine, then performing an action or Shuffle across each map then bringing out information afterwards


#### Apache Spark
Quicker because steps are in memory and chain together instead of round trips from step to disk to step to disk.

Only when we ask for output or use something is the action completed, does not hold any information in memory.

**Spark architecture** 
Driver programme -> Cluster manager -> Executors that perform certain actions

Spark is based on HDFS or S3 but handles it better

Main Components
- **Spark Core** - foundation, memory management, fault recovery, translating code into a DAG (flow chart) of tasks that do not contain loops
- **RDDs** - Not a component as such but the underlying structure Spark Core operates on 
	- Pandas DataFrame - working in a distributive fashion in the background
	- Resilient Distributive Datasets
	- Cannot be edited once created - any changes create a new one instead of altering an existing
	- Resilient as recipe that created the information is locally stored and any failed operation can be easily redone
	- Can bring back up new created information
	- Mostly old technology
- **Spark SQL** - query data with SQL or through an API
- **Spark Streaming** - Processes continuous, real-time streams of data through micro-batches
- **MLlib** - Scalable machine learning library, API similar to scikit-learn
- **Graphx** - Library for building and analysing graph structured data

**Big data pipeline:**
***Data in -> Distributed Storage -> Distributed Processing -> Consumer information***
- Storage can be in any format in any machine
- Processing can be done across all information all at once

