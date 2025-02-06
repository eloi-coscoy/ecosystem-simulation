public abstract class Terrain {
    int dx,dy;
    World _world;

    public Terrain( int __dx, int __dy, World __w )
	{
		dx = __dx;
        dy = __dy;
        _world = __w;
	}
	
	abstract public void step( );
}
