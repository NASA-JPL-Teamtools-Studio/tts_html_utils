import pytest

from tts_html_utils.core.palette import EvrPalette, VisDiffPalette


pytestmark = pytest.mark.unreviewed_ai


def test_class_subscript_matches_instance_lookup():
    assert EvrPalette['DIAGNOSTIC'] == EvrPalette()['DIAGNOSTIC']


def test_class_subscript_follows_aliases():
    assert VisDiffPalette['insert'] == VisDiffPalette()['green']


def test_class_subscript_raises_key_error_for_unknown_name():
    with pytest.raises(KeyError):
        VisDiffPalette['no_such_color']
