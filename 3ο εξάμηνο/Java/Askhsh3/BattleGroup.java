//Sthn java den xreiazetai na kanw import gia na doun klasseis alles klasseis
//Vlepoun xwris na kanw imort include etc.Arkei na exw ftiaksei prwta ton "gonio"
public class BattleGroup
{
   private String name;
   private StarShip ship1, ship2, ship3;
   private int speed, firePower;
   private static int numOfBattleGroups = 0;
 
   public BattleGroup(StarShip ship1, StarShip ship2, StarShip ship3)
   {
       numOfBattleGroups++;
       this.ship1 = ship1;
       this.ship2 = ship2;
       this.ship3 = ship3;
       //substring : oti epistrepsei to getName() to onoma , tha paroume to upostring apo to 0 mexri prin to 3 ,
       //ta tria prwta grammata.Ta + einai enwsh string.Einai mia etoimh methodos.
       name = "(Group-" + numOfBattleGroups + "): "
              + ship1.getName().substring(0,3) + "-"
              + ship2.getName().substring(0,3) + "-"
              + ship3.getName().substring(0,3);
       speed = (ship1.getSpeed() + ship2.getSpeed() + ship3.getSpeed())/3;
       firePower = ship1.getFirePower() + ship2.getFirePower()
                   +ship3.getFirePower();
   }
   
   public String getName()
   {
       return name;
   }
   
   public int getSpeed()
   {
       return speed;
   }
   
   public int getFirePower()
   {
       return firePower;
   }
   
   public void printGroupDetails()
   {
       System.out.println("The name if the BattleGroup is: " + getName()
       + "\nit's speed is: " + getSpeed() + "\nit's firepower is: "
       + getFirePower());
       System.out.println("and it has the following Starships:\n");
       ship1.printShipDetails();
       ship2.printShipDetails();
       ship3.printShipDetails();
       System.out.print("--------------------------------------\n\n");
   }
}
