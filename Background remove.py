#Python background remove project...
#Install four libraries before creating the project
# --> install "rembg[cpu]" pillow streamlit
#here cpu library is fourth library and this library pre installes in system so can't install it
##### FOR RUN THE CODE USE THIS COMMAND IN VS CODE TERMINAL..
#python -m streamlit run "c:\Users\Hp\Python Project\Background remove.py"

import streamlit as st
import os 
from PIL import Image
from rembg import remove

st.title("🖼️ AI Background Remover")
upload_file=st.file_uploader("Upload an Image")

if upload_file:
    img=Image.open(upload_file)

    st.subheader("Orignal Image")

    st.image(img, use_container_width=True)

    if st.button("Remove Background"):
        with st.spinner("Removing background... Please wait"):
            output=remove(img)

        st.subheader("Bacground Removed")

        st.image(output)
