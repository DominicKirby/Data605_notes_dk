## Error handling, file management, JSONs

#### .txt

![[Pasted image 20260910100942.png]]

Make sure to close the file in first case - second case done for you

![[Pasted image 20260910102044.png]]

![[Pasted image 20260910102715.png]]

"a" instead of "w" would instead add to the file instead of overwriting it 


#### .csv files 
- Separated by commas instead 
- Represented by lists of lists as its headers, then table heading etc.
- Can be imported in a *pd.dataframe* but not always applicable
- Import csv library (built-in) for easy writing, and reading


**Reading the .csv into the file**
![[Pasted image 20260910105808.png]]

**Transforming the .csv file columns**
![[Pasted image 20260910110458.png|990]]

**Writing to the .csv file**
![[Pasted image 20260910111018.png]]

**Calling all the functions in order**
Read in the current file -> Transform it into a new list of lists -> Create a new csv file with transformed data
![[Pasted image 20260910110954.png]]

#### .JSON files
(JavaScript Object Notation)

Required to be imported at the top of the file

json.load*s*( ) - take a str into a dictionary
json.load( ) - takes a file into a py dictionary

json.dump*s*( ) - creates a formatted json str
json.dump( ) - creates a json file


*s* - differentiates between formats of the inputted/ outputted json, with an *s* is strings
- Used predominantly to communicate with API's and servers.


