$fn = 128;

difference() {
	union() {
		translate(v = [-50.5, -47.0, 0]) {
			cube(size = [101, 94, 27]);
		}
	}
	union();
}
