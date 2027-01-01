import numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from scalecast.Forecaster import Forecaster
t=np.arange(1,133); y=100+2*t+.5*t**2
def mk(): return Forecaster(y=y[:120],current_dates=pd.date_range('2015-01-01',periods=120,freq='MS'),future_dates=12,test_length=12,validation_length=12)
for kw in ({'max_ar':0},{}):
    f=mk(); f.auto_Xvar_select(**kw); f.set_estimator('mlr'); f.manual_forecast(); print('DEMO trend',kw,f.get_regressor_names(),'last',round(float(f.forecast[-1]),1),'true',y[-1],'first',round(float(f.forecast[0]),1),y[120])
from scalecast.Forecaster import Forecaster
# history Jan 2015..Sep 2024; level 100 for Jan .. 210 for Dec
d=pd.date_range('2015-01-01',periods=117,freq='MS'); lev=lambda m:100+10*(m-1)
f=Forecaster(y=[lev(x.month) for x in d],current_dates=d,future_dates=3,test_length=0); f.add_seasonal_regressors('month',raw=False,dummy=True,drop_first=True); f.set_estimator('mlr'); f.manual_forecast()
print('DEMO dummies',[str(x)[:7] for x in f.future_dates],[round(float(v),1) for v in f.forecast],'true',[lev(x.month) for x in f.future_dates])
