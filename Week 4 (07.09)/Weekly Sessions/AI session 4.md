### AI for automation
**Workflow** - repeatable sequence of steps, 

***Input -> Sequence -> Decision -> Output***

### Automating workflows 

Predefined process that runs automatically when triggered by an event, carrying out tasks without intervention

***Trigger -> Action -> Conditions***

Not everything should be automated. 

#### Automation candidates
**Strong candidate** 
- Often
- Steps that are the same
- Deterministic outcomes
- Rule based decision
- Workflow delays have consequences

**Poor candidate**
- Rare
- Adaptable process
- Subjective outcomes
- Circumstance based decisions
- Workflow gone wrong has consequences

**Workflow tools**
- No-code or Low-code
- Dragging and configuring or small scripts
- Barrier to this is 0, except to build a safe one
- Personal (Yours') vs. Enterprise (The business' data)
- Power Automate
	- Microsoft integration - premiums cost extra
- Zapier
	- Fast personal and small team automation across web apps
- n8n
	- Technical and difficult sometimes

**Connector**
- Pre-built piece of plumbing that lets a workflow platform talk to another system 
- Added to workflows to perform interactions with an external system
- No-code automation

Power Automate - https://make.powerautomate/environment

#### AI powered workflows

Workflow with at least 1 step decided by a model

AI powered makes workflows probabilistic

**AI adds:**
- Unstructured input handling
- Edge case coverage 
- Intent not pattern matching
- Generation not transfer
- Easy modification
- Replaces rules
![[Pasted image 20260911152101.png]]
#### Responsible automation

Mistakes run every time the automation runs

Danger is one that works and makes silent mistakes

**Diligence by design**
- *Approval* actively agreeing before the flow continues
- *Escalation* every flow has an exit not a guess
- *Accountability* that one person owns it
- *Verification* checks it own truth against a source of truth

**![[Pasted image 20260911151929.png]]
**Assignment**

![[Pasted image 20260911154639.png]]