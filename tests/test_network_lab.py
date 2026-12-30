import unittest
from src.network_lab import *
class NetworkTests(unittest.TestCase):
    def test_subnet(self):
        self.assertEqual(subnet_info("10.20.0.70/27")["network"],"10.20.0.64/27")
        self.assertEqual(subnet_info("10.20.0.70/27")["host_count"],30)
    def test_point_to_point(self):
        self.assertEqual(subnet_info("10.0.0.0/31")["host_count"],2)
    def test_ipv6(self):
        self.assertEqual(subnet_info("2001:db8::1/64")["network"],"2001:db8::/64")
    def test_routes(self):
        routes=[("10.0.0.0/8","wide"),("0.0.0.0/0","default"),("10.20.0.64/27","specific")]
        self.assertEqual(route_lookup("10.20.0.70",routes),"specific")
        self.assertEqual(route_lookup("192.0.2.1",routes),"default")
    def test_ipv6_routes(self):
        self.assertEqual(route_lookup("2001:db8::1",[("::/0","v6"),("0.0.0.0/0","v4")]),"v6")
    def test_no_route(self):
        self.assertIsNone(route_lookup("192.0.2.1",[]))
    def test_vlan(self):
        self.assertTrue(vlan_path_allowed(20,20,[{10,20},{20,99}]))
        self.assertFalse(vlan_path_allowed(20,20,[{10,20},{99}]))
        self.assertFalse(vlan_path_allowed(10,20,[{10,20}]))
    def test_acl_cases(self):
        cases=[("10.20.0.10","tcp",443,"permit"),("10.20.0.10","tcp",22,"deny"),
               ("10.20.0.11","udp",53,"deny"),("10.20.0.97","tcp",22,"deny"),
               ("10.30.0.10","tcp",443,"permit")]
        for dest,proto,port,expected in cases:
            with self.subTest(dest=dest,port=port):
                self.assertEqual(acl_decision(POLICY,"10.20.0.70",dest,proto,port)[0],expected)
    def test_acl_order(self):
        self.assertEqual(acl_decision(POLICY[::-1],"10.20.0.70","10.20.0.10","tcp",22),("permit",1))
    def test_implicit_deny(self):
        self.assertEqual(acl_decision(POLICY,"192.0.2.1","10.20.0.10","tcp",443),("deny",None))
    def test_paths(self):
        edges=[("R1","R2",10),("R2","R3",10),("R1","R3",50)]
        self.assertEqual(shortest_path(edges,"R1","R3"),(20,("R1","R2","R3")))
        self.assertEqual(shortest_path([edges[0],edges[2]],"R1","R3"),(50,("R1","R3")))
        self.assertIsNone(shortest_path([edges[0]],"R1","R3"))
    def test_invalid_cost(self):
        with self.assertRaises(ValueError): shortest_path([("A","B",-1)],"A","B")
if __name__ == "__main__": unittest.main()
