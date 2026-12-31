# Score sheet clarification before reading answers

The original version of tw_hide_score.py used the field name
`geometry` both for the ID of a repeated layout and for the AUC of the
geometry-only model. The Python dictionary constructor would reject
that duplicate keyword. While writing the independent checker, before
running the held-out scorers, I changed the layout ID field and its
grouping lookup to `layout`. The geometry-only model remains `geometry`.
All inputs, model fits, predictions, grouping definition and thresholds
are unchanged. See the commit diff. This is a scoring implementation
repair and the earlier source remains in commit b9fd168dd83d08035dc1c1db77e8e1d168a3fed3.
