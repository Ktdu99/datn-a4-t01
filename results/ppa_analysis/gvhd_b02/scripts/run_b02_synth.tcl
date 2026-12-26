set ::env(OPENLANE_ROOT) "/openlane"

lappend auto_path $::env(OPENLANE_ROOT)

package require openlane

set design_dir $::env(FIFO_B02_DESIGN_DIR)

set run_tag $::env(FIFO_B02_TAG)

puts "B02_DESIGN_DIR=$design_dir"
puts "B02_RUN_TAG=$run_tag"

prep -design $design_dir -tag $run_tag

run_synthesis

puts "B02_SYNTHESIS_COMPLETED"
puts "RUN_DIR=$::env(RUN_DIR)"
