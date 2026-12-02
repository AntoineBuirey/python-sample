import pytest
import tempfile

from config.config import get_config

@pytest.mark.parametrize(
    "config_type, expected_class",
    [
        (".json", "JSONConfig"),
        (".toml", "TOMLConfig"),
        (".ini", "INIConfig"),
        (".cfg", "INIConfig"),
        (".env", "EnvConfig"),
        (".yaml", "YAMLConfig"),
        (".yml", "YAMLConfig")
    ],
)
def test_get_config(config_type, expected_class):
    with tempfile.NamedTemporaryFile("w+", delete=False, suffix=config_type) as f:
        config = get_config(f.name)
        assert config.__class__.__name__ == expected_class

