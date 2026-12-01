import pandapower as pp
import pandas as pd
from pandapower.networks.power_system_test_cases import case14


def run_powerflow(net):
    pp.runpp(net, enforce_q_lims=True)
    vm = net.res_bus.vm_pu
    return {
        "vmin_pu": vm.min(),
        "vmin_bus": vm.idxmin(),
        "vmax_pu": vm.max(),
        "vmax_bus": vm.idxmax(),
        "max_line_loading_percent": net.res_line.loading_percent.max(),
        "max_line": net.res_line.loading_percent.idxmax(),
        "max_trafo_loading_percent": net.res_trafo.loading_percent.max(),
        "losses_mw": net.res_line.pl_mw.sum() + net.res_trafo.pl_mw.sum(),
    }

