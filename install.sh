#!/bin/bash

# update repository
sudo apt update

# install dependencies
sudo apt install curl git neovim 

# install zotero
curl -sL https://raw.githubusercontent.com/retorquere/zotero-deb/master/install.sh | sudo bash
sudo apt update
sudo apt install zotero

# install opencode 
curl -fsSL https://opencode.ai/install | bash
