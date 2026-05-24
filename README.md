# Introduction 
The objective of this tool is to assist users in terms of any project related queries by fetching relevant artifacts and quotes from confluence page.

# Tools & Technologies:
Python
Azure DevOps REST API
Confluence REST API (JSESSIONID session cookie)
Azure OpenAI Service (for embeddings & chat/completions)
AzureChatOpenAI & AzureOpenAIEmbeddings (LangChain wrappers for Azure OpenAI)
FAISS (Facebook AI Similarity Search, for storing and searching embeddings)
Large Language Models (LLMs) - text-embedding-ada-002 & gpt-35-turbo
Azure AI Foundry
Visual Studio Code

# Steps Involved:
1.Create Azure OpenAI Service in Azure Portal
2.Deploy required models in Azure AI Foundry
3.Extract .md files from Azure DevOps Repo
4.Extract confluence pages from confluence space
5.Process the content 
6.Create Vector Embeddings 
7.Store Embeddings
8.Retrieve & Generate
9.Deploy the Agent 
