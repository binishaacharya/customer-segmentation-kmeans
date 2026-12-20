from streamlit.testing.v1 import AppTest
from segments import analyze

models, scores = analyze()
assert scores.Silhouette.idxmax() == 5
assert all(len(df)==stats.Customers.sum()==200 and len(stats)==k for k,(df,stats) in models.items())
app = AppTest.from_file("app.py",default_timeout=30).run()
assert not app.exception and len(app.get("plotly_chart"))==3
app.multiselect[0].set_value(["A"]).run()
assert not app.exception and len(app.dataframe[1].value)==22
for k in (2,10,5):
    app.slider[0].set_value(k).run()
    assert not app.exception and len(app.dataframe[0].value)==k
print("Tests passed")
