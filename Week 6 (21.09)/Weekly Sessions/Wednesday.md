
Tell me about yourself - Past -> Present -> Future

Greatest weakness - Crunching near deadline throughout education, if something is far away not feeling pressure to do it instantly.

Skills to be a data engineer - problem solving, analytics, technical capability, communication (with all different parties and stakeholders involved, technical vs non-technical teammates). 

Problem solving techniques - break down the problem into sequential understandable steps before starting anything, bitesize and easy to translate thoughts into action

5 years - enjoying my work but in a sector I care about

Why data - data background, and suits my skills perfectly, mathematic and analytical background


## NoSQL

**Scalability** - enable adding data to the server with limited memory, 
- **Vertically** - adding more CPU, RAM, or Storage
- **Horizontally** - Adding more servers and machines

**SQL** - Relational structured table-like schemas, scalable vertically and table based, all data format is specified. 

**NoSQL** - Still has specific structures but can look different record to record, semi-structured, horizontally scalable, dynamic schema, and can have different forms. Not good for transactional data systems.

**Database Types:**
- **Key Value Stores** (*JSON like*) - {City: 'New York City', State: 'New York'}
- **Document Database**
	- Organised documents of same file format (JSON, BSON, XML)
	- Can have different entries per document
- **Column Family** - Row, Row Key, and Name Value Timestamp (can vary) for each row key
- **Graph Stores** - Directional relationships "Julie listens to Rock Music"

***Document Database***
![[Pasted image 20260923110644.png|532]]

***Column Family***
![[Pasted image 20260923110843.png|542]]

***Graph Stores***
![[Pasted image 20260923111018.png|549]]



### MongoDB
#### Information
- Stores data in BSON (Looks like JSON), 
- Each object has ObjectID assigned by MongoDB
- **Document** **storage** - one document is similar to one row in a table
- Two main methods of data storage:
	- **Embedding** 
		- Add further information within the file itself 
		- Key with another document as a value
			- Like a dictionary in a dictionary
	- **Referencing**
		- Reference one document to another document 
		- Using ID to reference other other documents
		- Similar to the structure of relational but not consistent format for each document of same types
- More redundant data but easier to query
- Easier to delete but harder to recognise issues afterwards

#### Architecture
- **Scalability** - Replica Sets
	- All data logs on primary data servers are logged onto the data server from the client application
	- Read the data also from the secondary instead of the primary, which frees up the load on the primary
	- Read commands are handled efficiently 
	- Can still only write to one place 
- **Scalability** - Sharding 
	- Instead of just replicating just primary node, split the data into several servers
	- Config server keeps track of all the information on the location of data
	- Shards = subsets of the data 
	- Several routers to write to the different shards, each can write to any shard

#### MongoDB CRUD operations
**Create, Read, Update, Delete**

***C***
db.collection.insertOne 
db.collection.insertMany

***R***
db.collection.find(\*)
\* - query criteria, $xx references the operator xx, i.e. $gt = greater than

i.e. db.user.find(
	{ age : {$gt : 18}}
)

***U***
db.collection.updateOne()
db.collection.updateMany()
db.collection.replaceOne()

***D***
db.collection.delete()


