from unittest import mock

from azure.cli.core.azclierror import ValidationError
from azure.cli.core.util import CLIError
from azure.cli.command_modules.acs.custom import _update_addons
from azure.cli.command_modules.appservice.custom import _FunctionAppStackRuntimeHelper as Helper

for addon, key in (('monitoring', 'omsagent'), ('virtual-node', 'aciConnectorLinux')):
    instance = mock.MagicMock()
    instance.addon_profiles = {key: mock.Mock(enabled=True)}
    try:
        _update_addons(mock.MagicMock(), instance, 'sub', 'myrg', 'mycluster', addon, enable=True)
        raise AssertionError('no error raised')
    except CLIError as ex:
        print(ex)
        assert '"az aks disable-addons -a {} -n mycluster -g myrg" before'.format(addon) in str(ex)

helper = Helper.__new__(Helper)
helper._stacks = [Helper.Runtime(name='python', version='3.6', supported_func_versions=['3'], linux=True)]
try:
    helper.get_default_version('python', '4', is_linux=True)
    raise AssertionError('no error raised')
except ValidationError as ex:
    print(ex)
    assert 'runtime python with functions version 4 and os linux. Run' in str(ex).replace('os Linux', 'os linux')
