#import necessary libraries
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate,load_prompt
import streamlit as st 
#loading api key from .env file
load_dotenv()
st.header('Research Tool')
template = PromptTemplate(input_variables=["paper_input", "style_input", "length_input"],
    template="Explain the following research paper content \n{paper_input} in a {style_input} style and {length_input} length"
)
paper_input=st.text_input("Write the name of the research paper")
style_input=st.selectbox("Select Explanation Style",["Beginner-Friendly", 
                        "Technical","Code-Oriented","Mathematical"])

length_input=st.selectbox("Select Explanation Length",["Short(1-2 paragraph)",
                        "Medium(2-3 paragraph)","Large(detailed explanation)"])
#OpenAI model
model=ChatOpenAI(model='gpt-4')
#fill the placeholder 
prompt=template.invoke({
    "paper_input":paper_input,
    'style_input':style_input,
    'length_input':length_input})
if st.button("Summarize"):
    result=model.invoke(prompt)
    st.write(result.content)