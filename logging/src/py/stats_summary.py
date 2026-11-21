"""Ringkasan min/max/avg — implementasi Python."""


def stats_summary(*args, **kwargs):
    v = args[0]
    return {'min':min(v),'max':max(v),'avg':round(sum(v)/len(v),2)} if v else {'min':0,'max':0,'avg':0}
