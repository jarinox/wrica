# wrica
A conveniet **wr***apper* for **ica***rus* verilog (`iverilog`).

## Features
- Simulations through `iverilog` and `vvp`
- List modules an testbenches

## Why use a wrapper?
Calling iverilog to run a simulation typically looks something like this:
```
iverilog -g2012 -s tb_my_module -o sim *.sv unit/*.sv && vvp sim
```

However, most of the arguments stay the same, when simulating multiple testbenches. In wrica, this becomes just

```
wrica sim tb_my_module
```

wrica automatically finds `.sv` and `.v` files in your directory so you don't have to explicitly pass their paths.  
However, you can also explicitly specify include paths in a `wrica.yaml` file:
```yaml
include:
  - '**.sv' # all .sv files in this directory and all sub-directories
  - 'src/*.v' # all .v files in the src/ folder
iverilog:
  path: iverilog # path to executable 
  verilog_standard: '2012'
top_module: tb_my_module # setting a default to module, allows you to just use `wrica sim`
vvp:
  path: vvp # path to executable
  verbose: false
```
