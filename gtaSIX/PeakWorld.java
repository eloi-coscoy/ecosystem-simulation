
public class PeakWorld extends CAtoolbox {


	public static void main(String[] args) {

		// initialisation generale
	    
		int dx = 800;
		int dy = 800;
		
		int displayWidth = dx;  // 200
		int displayHeight = dy; // 200

		// pick dimension for display
		if ( displayWidth < 800 )
			displayWidth = 800;
		else
			if ( displayWidth > 600 )
				displayWidth = 600;
			else
				if ( displayWidth < 300 )
					displayWidth = displayWidth * 2; 
		if ( displayHeight < 800 )
			displayHeight = 800;
		else
			if ( displayHeight > 600 )
				displayHeight = 600;
			else
				if ( displayHeight < 300 )
					displayHeight = displayHeight * 2; 
		
		
		int delai = 200;//100; // -- delay before refreshing display -- program is hold during delay, even if no screen update was requested. USE WITH CARE. 
		int nombreDePasMaximum = Integer.MAX_VALUE;
		int it = 0;
		int displaySpeed = 1;//50; // from 1 to ...
		
		CAImageBuffer image = new CAImageBuffer(dx,dy);

	    ImageFrame imageFrame =	ImageFrame.makeFrame( "PeakWorld", image, delai, displayWidth, displayHeight );

	    // initialise l'ecosysteme
	    
		World world = new World(dx,dy,true,true);
		

		
	    // mise a jour de l'etat du monde
		
		while ( it != nombreDePasMaximum )
		{
			// 1 - display
			
			if ( it % displaySpeed == 0 )
				world.display(image); 

				
			// 2 - update
			world.it=it;
			world.step();
			
			// 3 - iterate
			
			it++;
			
			try {
				Thread.sleep(delai);
			} catch (InterruptedException e) 
			{
			}
		}
		
	}

}
