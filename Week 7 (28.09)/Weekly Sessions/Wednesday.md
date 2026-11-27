
**Google data centre video**
- Focus on balance with life and work
- Progressive security for more secure
- Crushing of none 100% clean data points
- Cooling technology changes several times (5 up to then)
- Water cooled > Air conditioning

#### Cloud resources
- **Ease of use** 
	- How simple and fast it is to setup, manage, and use computing power, storage, and software over the internet without physical hardware
	- Not easy to use -> not going to be used
- **Robustness**
	- The systems ability to maintain normal operations, withstand failures, and handle variable workloads or corrupt inputs without crashing or failure
- **Flexibility**
	- Ability for the system to adapt dynamically to changing business needs, including scaling, or reallocating power, storage and deployment models 
	- Don't need to buy and setup physical architecture, can be accessed easily
- **Cost**
	- Physical costing as well as cost of work to maintain and use



**Setting up AWS Instance**

name = data-605-dominic

generate key pair then add to .ssh file in directory (1st layer of security) 

change ssh configuration into my IP only (2nd layer of security)

All naming conventions follow data-605-...


 ssh -i ~/.ssh/data605-dominic-key.pem ubuntu@3.72.111.208

ssh -> private key location -> username@ip address

sudo apt update
sudo apt upgrade -y
sudo apt install nginx -y



Setting up mongod

Follow instructions on linux installation 
- https://www.mongodb.com/docs/manual/administration/install-community-linux/?linux-distro=ubuntu&linux-method=pkg

Set up security protocol to allow 27017

Allow for all ip addresses in sudo nano /etc/mongod.conf (0.0.0.0 bind ip)

Call mongo client in pycharm 

![[Pasted image 20260930141738.png]]
