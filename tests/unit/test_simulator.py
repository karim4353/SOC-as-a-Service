from simulator.generator import gen_event

def test_gen_event():
    ev = gen_event('tenant-test')
    assert 'tenant_id' in ev
    assert ev['tenant_id']=='tenant-test'
