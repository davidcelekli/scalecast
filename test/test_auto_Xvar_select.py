import numpy as np
import pandas as pd
import pytest

from scalecast.Forecaster import Forecaster


def make_forecaster(y):
	return Forecaster(
		y = y,
		current_dates = pd.date_range('2015-01-01', periods=len(y), freq='MS'),
		future_dates = 12,
		test_length = 12,
		validation_length = 12,
	)


# the trend that wins the search is the trend the object ends up with
@pytest.mark.parametrize('curve,order,expected', [
	(lambda t: 100 + 2 * t + 0.5 * t ** 2, 2, ['t', 't^2']),
	(lambda t: 100 + t ** 2 - 0.02 * t ** 3, 3, ['t', 't^2', 't^3']),
	(lambda t: 100 * np.log(t), 2, ['lnt']),
	(lambda t: 100 * np.log(t) ** 2, 2, ['lnt', 'lnt^2']),
	(lambda t: 100 * np.log(t) ** 3, 3, ['lnt', 'lnt^2', 'lnt^3']),
])
def test_keeps_winning_trend(curve, order, expected):
	t = np.arange(1, 121)
	f = make_forecaster(curve(t) + np.random.default_rng(0).normal(scale=.01, size=120))
	f.auto_Xvar_select(
		decomp_trend = False,
		try_seasonalities = False,
		max_ar = 0,
		max_trend_poly_order = order,
	)
	assert f.get_regressor_names() == expected


# 100 + 2t + 0.5t^2, found and forecast with the default arguments
def test_default_arguments_forecast_a_curve():
	t = np.arange(1, 133)
	y = 100 + 2 * t + 0.5 * t ** 2
	f = make_forecaster(y[:120])
	f.auto_Xvar_select(max_ar=0)
	f.set_estimator('mlr')
	f.manual_forecast()
	np.testing.assert_allclose(f.forecast, y[120:], rtol=1e-3)


def main():
	assert pytest.main([__file__]) == 0


if __name__ == '__main__':
	main()
