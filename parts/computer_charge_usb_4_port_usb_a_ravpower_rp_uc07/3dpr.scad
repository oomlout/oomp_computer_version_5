$fn = 128;

difference() {
	union() {
		translate(v = [-29.5, -45.0, 0]) {
			cube(size = [59, 90, 25]);
		}
	}
	union();
}
