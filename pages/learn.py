# import streamlit as st

# st.title("Just Learning Streamlit Basics")

# """
# # My first app
# Here's our first attempt at using data to create a table:
# """

# import streamlit as st
# import pandas as pd
# df = pd.DataFrame({
#   'first column': [1, 2, 3, 4],
#   'second column': [10, 20, 30, 40]
# })

# df

import streamlit as st
import pandas as pd
import numpy as np
df= pd.read_csv("data/titanic_cleaned.csv")
st.dataframe(df)

chart_data = pd.DataFrame(
     np.random.randn(20, 3),
     columns=['a', 'b', 'c'])
st.line_chart(chart_data)

st.line_chart(chart_data)