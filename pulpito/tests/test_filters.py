from pulpito import filters


class TestYamlFilter(object):
    def test_keys_are_sorted(self):
        out = str(filters.yaml_filter({'b': 1, 'a': {'d': 2, 'c': 3}}))
        assert out.index('>a<') < out.index('>c<') < out.index('>d<')
        assert out.index('>d<') < out.index('>b<')

    def test_keys_are_marked(self):
        out = str(filters.yaml_filter({'os_type': 'ubuntu'}))
        assert out == '<span class="yaml-key">os_type</span>: ubuntu'

    def test_list_of_mappings(self):
        out = str(filters.yaml_filter({'roles': [{'name': 'a'}]}))
        assert '- <span class="yaml-key">name</span>: a' in out

    def test_values_are_escaped(self):
        out = str(filters.yaml_filter({'k': '<script>'}))
        assert '<script>' not in out
        assert '&lt;script&gt;' in out

    def test_multiline_string_is_a_block(self):
        out = str(filters.yaml_filter({'reason': 'first: line\nsecond: line'}))
        assert out.splitlines() == [
            '<span class="yaml-key">reason</span>: |-',
            '  first: line',
            '  second: line',
        ]

    def test_text_is_plain_yaml(self):
        import re
        import yaml
        obj = {'targets': {'ubuntu@host': 'key'}, 'nums': [1, 2], 'none': None}
        out = str(filters.yaml_filter(obj))
        text = re.sub('<[^>]+>', '', out)
        assert yaml.safe_load(text) == obj
