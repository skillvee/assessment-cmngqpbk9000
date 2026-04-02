from analysis.utils.experiment_helpers import apply_android_correction

def test_android_correction():
    # 120 counts should be corrected to 100 for version 12.4
    assert apply_android_correction(120, '12.4') == 100
    # No change for other versions
    assert apply_android_correction(120, '13.0') == 120

def test_lift_calculation():
    # TODO: Add tests for calculate_lift
    pass