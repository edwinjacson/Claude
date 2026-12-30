# Claude
Pre-requisite:
* python
* git
* python-venv

Setup step:
* python -m venv .venv
* source .venv/bin/activate (for bash)
* .\.venv\Scripts\Activate.ps1 (for powershell)
* pip install anthropic==1.13.0 python-dotenv==1.2.4
* pip freeze > requirements.txt

* python -m pip install anthropic==1.13.0
 
* install ant cli (bash)
* install go fpr powershell?
curl -fsSL https://platform.claude.com/install/ant.sh | sh
ant auth login
ant messages create --model claude-opus-5-5 --max-tokens 1024 --message "{role: user, content: 'Hello, world'}"