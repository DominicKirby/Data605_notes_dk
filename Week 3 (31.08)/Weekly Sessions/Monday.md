

## SQL questions

**What is SQL and what is it used for?**
- Programming language to work with data
**What is the difference between a database and a table?**
- Database > table, has many tables in one databases
**What is a primary key?**
- Unique identify for any piece of data
**What is a foreign key?**
- Data in a table that references another table to call information from
**What is the purpose of the `SELECT` statement?**
- Select a row of data from a table
**What is the difference between `WHERE` and `HAVING`?**
- WHERE - main filtering clause
- HAVING - after the group by clause
**-What is the difference between `COUNT(*)` and `COUNT(column_name)`?**
- `COUNT(*)` does all entries in the table, `COUNT(column_name)` counts all the not null entries in that column
**What is a NULL value?**
- An empty entry in the table
**How do you sort data in SQL?**
- ORDER BY, WHERE, HAVING



## Joins and Subqueries

Joins on the assessment, Subqueries not 

#### Joining
- SQL keyword to combine matched rows from two or more tables
- Create a list of combined rows of matching data 
- Link foreign key to another piece of info the first is referencing

**Types of joins** 
- ***INNER JOIN***
	- Returns the matched key in both tables
- ***LEFT JOIN or LEFT OUTER JOIN***
	- Returns all rows from the left table and the matched rows from the right table regardless of any match
	- When no match exists the missing side will contain NULL
- ***RIGHT JOIN or RIGHT OUTER JOIN***
	- Return all rows from the right table and the matched rows from the left table regardless of matching entry in the left 
- ***FULL JOIN or FULL OUTER JOIN***
	- Returns all rows regardless of any match
	- When no match exists the missing side will contain NULL

***INNER JOIN* Example** 

![[Pasted image 20260901102008.png]]

Standard practice is initials, but watch for repeats, i.e. products and prices


#### Subqueries
- Nested query inside another SELECT statement
- Take the result of one query and apply them to another query

