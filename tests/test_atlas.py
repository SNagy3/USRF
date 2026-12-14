import numpy as np
from usrf.experiments import embedding,comparison_table,record
def test_embedding():
    x,y,z=embedding()
    assert np.allclose(z*z,8*(np.hypot(x,y)-2))
def test_record():
    assert record({"x":1,"y":2})["experiment_id"]==record({"y":2,"x":1})["experiment_id"]
    assert record({"x":1})["experiment_id"]!=record({"x":2})["experiment_id"]
def test_comparison():
    d=comparison_table([("schwarzschild",0.),("hayward",.5)])
    assert len(d)==2 and d.max_consistency_error.max()<1e-6
