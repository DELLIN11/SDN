from mininet.topo import Topo
from mininet.node import Node

# Превращаем узел в настоящий L3-маршрутизатор
class LinuxRouter(Node):
    def config(self, **params):
        super(LinuxRouter, self).config(**params)
        self.cmd('sysctl net.ipv4.ip_forward=1')

    def terminate(self):
        self.cmd('sysctl net.ipv4.ip_forward=0')
        super(LinuxRouter, self).terminate()

class TwoSubnetTopo(Topo):
    def build(self):
        # 1. Добавляем центральный маршрутизатор с IP-адресом первой сети
        r1 = self.addNode('r1', cls=LinuxRouter, ip='10.0.1.1/24')

        # 2. Добавляем SDN-свитчи (теперь они получат правильные номера 1 и 2)
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')

        # 3. Добавляем хосты
        h1 = self.addHost('h1', ip='10.0.1.10/24', defaultRoute='via 10.0.1.1')
        h2 = self.addHost('h2', ip='10.0.1.11/24', defaultRoute='via 10.0.1.1')
        h3 = self.addHost('h3', ip='10.0.2.10/24', defaultRoute='via 10.0.2.1')
        h4 = self.addHost('h4', ip='10.0.2.11/24', defaultRoute='via 10.0.2.1')
        h5 = self.addHost('h5', ip='10.0.3.10/24', defaultRoute='via 10.0.3.1') # Интернет

        # 4. Линки хостов к их свитчам/роутерам
        self.addLink(h1, s1)
        self.addLink(h2, s1)
        self.addLink(h3, s2)
        self.addLink(h4, s2)

        # 5. Подключаем свитчи и интернет к роутеру (назначая IP-шлюзы на порты роутера)
        self.addLink(s1, r1, intfName2='r1-eth1', params2={'ip': '10.0.1.1/24'})
        self.addLink(s2, r1, intfName2='r1-eth2', params2={'ip': '10.0.2.1/24'})
        self.addLink(h5, r1, intfName2='r1-eth3', params2={'ip': '10.0.3.1/24'})

topos = {'twosubnet': (lambda: TwoSubnetTopo())}