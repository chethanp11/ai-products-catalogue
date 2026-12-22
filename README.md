# Product prototypes

A collection of small Python applications and experiments. Each folder explores a separate idea, from choosing a chart for a dataset to building a game in Streamlit.

## Pick an example

| Project | What to explore |
| --- | --- |
| [Chartly](chartly/) | How a data file is read, a chart type is chosen and the result is displayed. |
| [Calculator](calculator/) | Geometry and arithmetic in a Streamlit interface. |
| [SIP](SIP/) | How a monthly contribution, rate and investment period affect a savings projection. |
| [Riddles](riddles/) | How a game presents generated riddles to a player. |

## Read one project end to end

Start with the [Chartly interface](chartly/app_chartly.py), then follow `read_data`, `determine_chart_type` and `generate_chart` into the [implementation](chartly/main_chartly.py). Compare the behavior with the [test file](chartly/test_main_chartly.py).

These prototypes vary in completeness. Check imports and local configuration in the folder you choose. Some examples rely on configuration outside the repository, and some source files contain draft text.
