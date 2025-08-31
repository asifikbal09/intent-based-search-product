// components/ResultCard.tsx
import { Card, CardContent } from "@/components/ui/card";
import { Heart, ShoppingCart, Star } from "lucide-react";

export default function ResultCard({ data }: { data: any }) {
  return (
   <Card className="group relative overflow-hidden transition-all duration-300 hover:scale-105 hover:shadow-2xl bg-white border-0 shadow-lg">
      {/* Product Image */}
      <div className="relative  bg-gradient-to-br from-purple-100 to-pink-100">
        {data.imgUrl ? (
          <img
            src={data.imgUrl || "/placeholder.svg"}
            alt={data.title || "Product"}
            className="w-full h-50 transition-transform duration-300 group-hover:scale-110"
          />
        ) : (
          <div className="w-full h-48 flex items-center justify-center bg-gradient-to-br from-indigo-100 to-purple-100">
            <ShoppingCart className="w-12 h-12 text-indigo-400" />
          </div>
        )}

        {/* Favorite button */}
        <button className="absolute top-3 right-3 w-8 h-8 bg-white/90 backdrop-blur-sm rounded-full flex items-center justify-center transition-all duration-200 hover:bg-white hover:scale-110">
          <Heart className="w-4 h-4 text-gray-600 hover:text-red-500" />
        </button>

        {/* Price badge */}
        {data.price && (
          <div className="absolute top-3 left-3 bg-gradient-to-r from-emerald-500 to-teal-500 text-white px-3 py-1 rounded-full font-bold text-xl shadow-lg">
            ${data.price}
          </div>
        )}
      </div>

      <CardContent className="p-4">
        {data.title ? (
          <>
            {/* Product Title */}
            <h2 className="text-lg font-bold text-gray-900 mb-2 line-clamp-2 text-balance group-hover:text-indigo-600 transition-colors">
              {data.title}
            </h2>

            {/* Description */}
            <p className="text-sm text-gray-600 mb-3 line-clamp-2 leading-relaxed text-pretty">{data.description}</p>

            {/* Stars Rating */}
            {data.stars && (
              <div className="flex items-center gap-2 mb-4">
                <div className="flex items-center">
                  {[...Array(5)].map((_, i) => (
                    <Star
                      key={i}
                      className={`w-4 h-4 ${
                        i < Math.floor(data.stars) ? "text-amber-400 fill-amber-400" : "text-gray-300"
                      }`}
                    />
                  ))}
                </div>
                <span className="text-sm font-medium text-gray-700">
                  {data.stars} ({Math.floor(Math.random() * 100) + 10} reviews)
                </span>
              </div>
            )}

            {/* Add to Cart Button */}
            <button className="w-full bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 text-white font-semibold py-2.5 px-4 rounded-lg transition-all duration-200 flex items-center justify-center gap-2 shadow-md hover:shadow-lg">
              <ShoppingCart className="w-4 h-4" />
              Add to Cart
            </button>
          </>
        ) : (
          <p className="text-gray-800 font-medium leading-relaxed text-pretty">{data.message}</p>
        )}
      </CardContent>

      {/* Bottom gradient accent */}
      <div className="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500" />
    </Card>
  );
}
