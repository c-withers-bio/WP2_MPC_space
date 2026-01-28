---
name: fastmpc_estab
description: A workflow to setup a fastmpc configuration
---

# FastMPC Establishment Skill

This is a workflow to setup a fastmpc configuration. Agent will setup the fastmpc configuration based on the user's request. 

## Instructions

1. Source the annotation guideline from the user, usually provided via a link to a github md file
2. Understand the context which defines these entity types
3. Using a provided input file, produce an annotated file, in the IOB CoNLL format, with the following columns:
    - Token
    - Tag
4. Save the output file in the same directory as the input file, with the suffix "_annotated" before the file extension