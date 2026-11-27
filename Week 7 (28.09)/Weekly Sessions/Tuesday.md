#### PySpark
**Definition**
- Python API to deal with data in the Apache software 
- Spark jobs work in parallel over a cluster of machines
- PySpark is how we interact with Spark

### Databricks and PySpark

**Databricks**
- Combination of everything in one platform  
	- Data engineering
	- Data warehousing
	- Data science
	- AI development 
- Unified security and governance models

**Delta Lake**
- Open source storage layer, ACID transactions (Atomicity, Consistency, Isolation, Durability) to Spark and Cloud Data Lakes
- Scalable metadata handling, version control
- Optimized layout indexing

**PySpark**
- **Core Information**
	- Python API for Apache Spark, allows distributed data processing and machine learning at scale
	- Spark DataFrame is a distributed collection of data organized into different named columns
	- DataFrame can be created from various sources (CSV, JSON, Hive Table) or by parallelizing existing python collections
- **Common operations**
	- **Transformations** 
		- .select()
		- .filter()
		- .where()
		- .groupBy()
		- .agg()
		- .join()
		- .sort()
	- **Actions**
		- .show()
		- .collect()
		- .count()
		- .take()
		- .write()
- **Handling missing data**
	- .na.drop()
	- .na.fill()

Can you pandas on Databricks, native support of the Pandas API 


### Agile and Scrum


Agile - the ways of adapting the tasks in a project and constant improvement of the method to ensure correct output at the end. Splitting big tasks into smaller manageable chunks. 

Scrum:
Product Backlog -> Sprint Backlog -> Daily Scrum -> Tackling tasks -> Sprint Review -> Sprint Retrospective

Scrum Master controls holistic side of the project

Product Owner - takes responsibility for the product backlog and the priority of certain tasks

Equal and fair treatment of the development team, pick off the top of the list for each user story in order of priority

Agile methodologies are slower but more filled out and guarantee a full well developed product at the end of it 

Agile Values
- **Individuals and interactions** over processes and tools.
    
- **Working software** over comprehensive documentation.
    
- **Customer collaboration** over contract negotiation.
    
- **Responding to change** over following a plan.


