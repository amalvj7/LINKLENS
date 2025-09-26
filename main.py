import os
import streamlit as st
import pickle
import time
from langchain.llms import OpenAI
from langchain.vectorstores import FAISS
from langchain.document_loaders import UnstructuredURLLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.chains import RetrievalQAWithSourcesChain
from dotenv import load_dotenv

# Load environment variables first
load_dotenv()

llm = OpenAI()


st.title("LinkLens ")
st.sidebar.title("here the the input for urls")

main_placeholder  = st.empty()

urls  = []
for i in range(3):
    url  = st.sidebar.text_input(f'url :: {i+1}')
    if url:
        urls.append(url)


url_processed  = st.sidebar.button("press here to process the url")
if url_processed:
    # Filter out empty URLs
    urls = [url for url in urls if url.strip()]
    if not urls:
        st.error("Please enter at least one URL")
    else:
        #fetching the data from the url
        loader  = UnstructuredURLLoader(urls = urls)
        data = loader.load()
        main_placeholder.text("data loaded from the url succesfully")


        #splitting the data
        text_splitter = RecursiveCharacterTextSplitter(
            separators=['\n\n', '\n', '.', ','],
            chunk_size = 1000
        )
        docs  = text_splitter.split_documents(data)
        main_placeholder.text("data splitted succesfully ")


        #converting the data into vector
        embeddings  = OpenAIEmbeddings()
        vectorstore_openai = FAISS.from_documents(docs, embeddings)
        main_placeholder.text("data is converted into vector and stored into vector database")
        time.sleep(2)


        #saving the vector index into an file using pickle
        file_path   = "vector_store_openai.pkl"
        with open(file_path , 'wb') as f:
            pickle.dump(  vectorstore_openai , f)


    #here start the duty of LLM
    query  = main_placeholder.text_input("enter the question here :: ")
    if query:
        if os.path.exists(file_path):
            with open(file_path , 'rb') as f:
                vector_store  = pickle.load(f)
                chain = RetrievalQAWithSourcesChain.from_llm(llm=llm, retriever=vector_store.as_retriever())
                result = chain({"question": query}, return_only_outputs=True)

                # result will be a dictionary of this format --> {"answer": "", "sources": [] }
            st.header("Answer")
            st.write(result["answer"])

            # Display sources, if available
            sources = result.get("sources", "")
            if sources:
                st.subheader("Sources:")
                sources_list = sources.split("\n")  # Split the sources by newline
                for source in sources_list:
                    st.write(source)





    



