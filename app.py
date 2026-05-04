import streamlit as st 
from calling_api import code_debugger
from PIL import Image 
st.title("AI Code Debugger",anchor=False)
st.markdown("Upload upto 3 photos to code debugs")
st.divider()
with st.sidebar:
    st.header("Control")
    images=st.file_uploader(
        "Upload your image",
        ['jpg','jpeg','png'],
        accept_multiple_files=True
    )
    if images:
        if len(images)>3:
            st.error("Upload MAX 3 images")
        else:
            st.markdown("Upload image")
            clm=st.columns(len(images))
            for i,img in enumerate(images):
                with clm[i]:
                    st.image(img) 
    select_option=st.selectbox(
                "Select your option",
                ("Hints","Solution with code"),index=None )   
    pressed=st.button("Click to initiate AI",type="primary")

if pressed:
    if not images:
        st.error("You must upload a image")
    if not select_option:
        st.error("You must select a option")
    if images and select_option:
        # images convert to pil_images
        pil_images=[]
        for img in images:
            pil_image=Image.open(img)
            pil_images.append(pil_image)

        with st.container(border=True):
            st.subheader(f"Your {select_option}")
            with st.spinner("AI is debugging your code"):
                code_debugs=code_debugger(pil_images,select_option)
                st.markdown(code_debugs)                               