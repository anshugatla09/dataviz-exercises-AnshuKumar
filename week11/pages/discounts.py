# pages/discounts.py - Diagnose: "How do discounts affect profit?"
import streamlit as st
from utils import load_data, kpis

df = load_data()
period = f"{df['order_year'].min()}-{df['order_year'].max()}"

discounted = df[df['discount'] > 0]
full_price = df[df['discount'] == 0]
disc, full = kpis(discounted), kpis(full_price)

share_discounted = disc['sales'] / df['sales'].sum()
margin_gap = (disc['margin'] - full['margin']) * 100
loss_lines = int(df['profit'].lt(0).sum())

st.title('How do discounts affect profit?')
st.caption(
    f'All Superstore order lines, {period}. '
    'Discounted lines (discount > 0) are compared with full-price lines.'
)

c1, c2, c3 = st.columns(3)
c1.metric(
    'Sales sold at a discount',
    f'{share_discounted:.0%}',
    border=True,
    height='stretch',
)
c2.metric(
    'Margin on discounted lines',
    f"{disc['margin']:.1%}",
    f'{margin_gap:+.1f} pts vs full price ({full["margin"]:.1%})',
    delta_color='blue' if margin_gap >= 0 else 'orange',
    border=True,
    height='stretch',
)
c3.metric(
    'Loss-making order lines',
    f'{loss_lines:,} of {len(df):,}',
    border=True,
    height='stretch',
)
